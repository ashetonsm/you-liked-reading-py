from flask import (
    Flask, Blueprint, flash, g, redirect, render_template, request, url_for
)
from pathlib import Path
import json
from werkzeug.exceptions import abort
from .getLiked import calculate_liked_videos, get_authenticated_service
from .ytDataAuth import get_authorization_url_state, fetch_access_token, revoke_credentials

bp = Blueprint('home', __name__)
bookData = []
p = Path(__file__).with_name('books.json')
with open(p, "r") as file:
    bookData = json.load(file)
    bookData = bookData.get("Data")
listLen = len(bookData)

@bp.route('/', methods=['POST'])
def handle_post():
    # result is a list of strings, but it's undefined if you try to read it as result[#]. 
    # Just read it as "for s in result."
    result = calculate_liked_videos(get_authenticated_service())
    return render_template('result.html', result = result, books = bookData, listLen = listLen)

@bp.route('/authorize')
def authorize():
    return get_authorization_url_state()

@bp.route('/callback')
def oauth2callback():
    fetch_access_token()
    return 'fetched access token'

@bp.route('/revoke')
def revoke():
    revoke_credentials()

@bp.route('/clear')
def clear_credentials():
  if 'credentials' in flask.session:
    del flask.session['credentials']
  return ('Credentials have been cleared.<br><br>' +
          print_index_table())

@bp.route('/', methods=['GET'])
def handle_get():
    return render_template('base.html', books = bookData, listLen = listLen)