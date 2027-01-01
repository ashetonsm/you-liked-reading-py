from flask import Flask, redirect, render_template, request, session, url_for, app
from pathlib import Path
import json
import google_auth_oauthlib
from __init__ import create_app
from getLiked import calculate_liked_videos, get_authenticated_service

SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
CLIENT_SECRETS_FILE = Path(__file__).with_name("YouLikedReading_Credentials.json")
app = create_app()

bookData = []
p = Path(__file__).with_name("books.json")
with open(p, "r") as file:
    bookData = json.load(file)
    bookData = bookData.get("Data")
listLen = len(bookData)


@app.route("/", methods=["POST"])
def handle_login():
    res = get_authenticated_service()
    session.modified = True
    return res[0]


@app.route("/callback/")
def callback():
    authorization_response = request.url
    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        state=session.get("state"),
        code_verifier=session.get("code_verifier"),
    )
    flow.redirect_uri = url_for("callback", _external=True)

    flow.fetch_token(authorization_response=authorization_response)

    # Store the credentials in browser session storage, but for security: client_id, client_secret,
    # and token_uri are instead stored only on the backend server.
    credentials = flow.credentials
    session["credentials"] = {
        "token": credentials.token,
        "refresh_token": credentials.refresh_token,
        "granted_scopes": credentials.granted_scopes,
    }
    result = calculate_liked_videos(credentials)
    session["calculation"] = result
    session.modified = True
    return redirect(url_for("handle_login"))


@app.route("/", methods=["GET"])
def handle_get():
    if "calculation" in session:
        return render_template(
            "result.html",
            result=session.get("calculation"),
            books=bookData,
            listLen=listLen,
        )
    return render_template("base.html", books=bookData, listLen=listLen)


if __name__ == "__main__":
    app.run(ssl_context=("cert.pem", "key.pem"))
