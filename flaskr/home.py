from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for
from pathlib import Path
import json
from werkzeug.exceptions import abort
from .getLiked import calculate_liked_videos, get_authenticated_service

bp = Blueprint("home", __name__)
bookData = []
p = Path(__file__).with_name("books.json")
with open(p, "r") as file:
    bookData = json.load(file)
    bookData = bookData.get("Data")
listLen = len(bookData)


@bp.route("/", methods=["POST"])
def handle_post():
    if not session or not session['state']:
        session['state'] = get_authenticated_service()[1]
    print("get_authenticated_service()'s state:", session['state'])
        
    # result is a list of strings, but it's undefined if you try to read it as result[#].
    # Just read it as "for s in result."
    result = [0, 1, 2, 3, 4]
    # calculate_liked_videos()
    return render_template(
        "result.html", result=result, books=bookData, listLen=listLen
    )


@bp.route("/", methods=["GET"])
def handle_get():
    data = "How much could you have read in the amount of time you spent watching your last 5 liked videos?"
    return render_template("base.html", data=data, books=bookData, listLen=listLen)
