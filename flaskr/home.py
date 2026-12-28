from flask import Blueprint, Flask, redirect, render_template, request, session, url_for
from pathlib import Path
import json
import google_auth_oauthlib
from urllib.parse import urlparse
from urllib.parse import parse_qs
from .getLiked import calculate_liked_videos, get_authenticated_service

SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
CLIENT_SECRETS_FILE = Path(__file__).with_name("YouLikedReading_Credentials.json")
app = Flask(__name__)

bp = Blueprint("home", __name__)
bookData = []
p = Path(__file__).with_name("books.json")
with open(p, "r") as file:
    bookData = json.load(file)
    bookData = bookData.get("Data")
listLen = len(bookData)


@bp.route("/", methods=["POST"])
def handle_post():
    if "calculation" in session:
        print("session['calculation'] in handle_post: ", session.get("calculation"))

        return render_template(
            "result.html", result=session.get('calculation'), books=bookData, listLen=listLen
        )
    res = get_authenticated_service()
    print("res[0]:", res[0])
    print("res[1]:", res[1])
    print("res[2] in handle_post: ", res[2])
    print("session['code_verifier'] in handle_post: ", session.get("code_verifier"))
    return res[0]


@bp.route("/callback/")
def callback():
    # session['code_verifier'] is changing between handle_post() and callback()
    if "code_verifier" in session:
        print("session['code_verifier'] exists.")
        print("session['code_verifier'] in callback: ", session.get("code_verifier"))
    else:
        print("Key 'code_verifier' does not exist")

    # BEGIN Get same state from request.url
    authorization_response = request.url
    # url = authorization_response
    # parsed_url = urlparse(url)
    # captured_value = parse_qs(parsed_url.query)["state"][0]

    # Just use this since storing state in session doesn't work
    # JK this can probably be replaced now that session works.
    # print("captured_value:", captured_value)
    # END get same state from request.url

    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        state=session.get("state"),
        code_verifier=session.get("code_verifier"),
    )
    flow.redirect_uri = url_for("home.callback", _external=True)
    print("session['code_verifier'] from callback():", session.get("code_verifier"))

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
    return redirect(url_for('home.handle_post'))



@bp.route("/", methods=["GET"])
def handle_get():
    return render_template("base.html", books=bookData, listLen=listLen)
