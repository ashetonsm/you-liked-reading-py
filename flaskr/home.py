from flask import (
    Flask, Blueprint, flash, g, redirect, render_template, request, url_for, session
)
from pathlib import Path
import google_auth_oauthlib.flow
import json
from werkzeug.exceptions import abort
from .getLiked import calculate_liked_videos, get_authenticated_service
from .ytDataAuth import get_authorization_url_state, fetch_access_token, revoke_credentials

scopes = ['https://www.googleapis.com/auth/youtube.readonly']
client_secrets_file = Path(__file__).with_name('YouLikedReading_Credentials.json')


bp = Blueprint('home', __name__)
bookData = []
p = Path(__file__).with_name('books.json')

with open(p, "r") as file:
    bookData = json.load(file)
    bookData = bookData.get("Data")
    
listLen = len(bookData)

def credentials_to_dict(credentials):
  return {'token': credentials.token,
          'refresh_token': credentials.refresh_token,
          'granted_scopes': credentials.granted_scopes}

@bp.route('/', methods=['POST'])
def handle_post():
    # result is a list of strings, but it's undefined if you try to read it as result[#]. 
    # Just read it as "for s in result."
    result = calculate_liked_videos(get_authenticated_service())
    return render_template('result.html', result = result, books = bookData, listLen = listLen)

@bp.route('/authorize')
def authorize():
    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(client_secrets_file,
        scopes=scopes)
    
    flow.redirect_uri = 'https://localhost:5000/callback/'
    flow.code_verifier = 'dev'

    # Generate URL for request to Google's OAuth 2.0 server.
    authorization_url, state = flow.authorization_url(
        # Enable offline access so that you can refresh an access token without
        # re-prompting the user for permission.
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent')
    # Store the state so the callback can verify the auth server response.
    session['state'] = state
    print("session from get_authorization_url_state", session)
    return redirect(authorization_url)

@bp.route('/callback/')
def oauth2callback():
    print("session from fetch_access_token", session)
    print("session.state from fetch_access_token", session.get('state'))
    state = session.get('state')
    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        client_secrets_file,
        scopes=scopes,
        state=state)
    
    flow.redirect_uri = 'https://localhost:5000/callback/'
    flow.code_verifier = 'dev'

    authorization_response = request.url
    print("request.Request: ", request)
    print("flow: ", flow)
    
    # This contains: access_token, expires_in, refresh_token, scope, token_type, refresh_token_expires_in, 
    # and expires_at
    credentials = flow.fetch_token(authorization_response=authorization_response)

    # Store the credentials in browser session storage, but for security: client_id, client_secret,
    # and token_uri are instead stored only on the backend server.

    print('credentials: ', credentials)
    session['credentials'] = {
        'token': credentials.get('access_token'),
        'refresh_token': credentials.get('refresh_token'),
        'granted_scopes': credentials.get('scope')
        }

    print('credentials after everything: ', session.get('credentials'))

    return redirect('/')


@bp.route('/revoke')
def revoke():
    revoke_credentials()

@bp.route('/clear')
def clear_credentials():
  if 'credentials' in session:
    del session['credentials']
  return ('Credentials have been cleared.<br><br>' +
          print_index_table())

@bp.route('/', methods=['GET'])
def handle_get():
    return render_template('base.html', books = bookData, listLen = listLen)