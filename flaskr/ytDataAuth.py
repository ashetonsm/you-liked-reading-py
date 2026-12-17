
from pathlib import Path
import google_auth_oauthlib.flow
import flask
from flask import (
    redirect, session
)

scopes = ['https://www.googleapis.com/auth/youtube.readonly']
client_secrets_file = Path(__file__).with_name('YouLikedReading_Credentials.json')

def get_authorization_url_state():

    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(client_secrets_file,
        scopes=scopes)

    # This is actually the callback url, which needs to run to create and store the session data.
    # Right now, nothing is being stored, so flask.session['credentials'] doesn't exist,
    # only ['scope']
    # flow.redirect_uri = flask.url_for('home.oauth2callback', _external=True)
    # flow.redirect_uri = flask.url_for('https://localhost:5000/callback/', _external=True)
    flow.redirect_uri = 'https://localhost:5000/callback/'

    # Generate URL for request to Google's OAuth 2.0 server.
    # Use kwargs to set optional request parameters.
    authorization_url, state = flow.authorization_url(
        # Recommended, enable offline access so that you can refresh an access token without
        # re-prompting the user for permission. Recommended for web server apps.
        access_type='offline',
        # Optional, enable incremental authorization. Recommended as a best practice.
        include_granted_scopes='true',
        # Optional, if your application knows which user is trying to authenticate, it can use this
        # parameter to provide a hint to the Google Authentication Server.
        # login_hint='hint@example.com',
        # Optional, set prompt to 'consent' will prompt the user for consent
        prompt='consent')
    # Store the state so the callback can verify the auth server response.
    flask.session['state'] = state
    print("flask.session from get_authorization_url_state", flask.session)
    return redirect(authorization_url), state

def fetch_access_token():
    print("flask.session from fetch_access_token", flask.session)
    state = flask.session['state']
    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        client_secrets_file,
        scopes=scopes,
        state=state)
    # flow.redirect_uri = flask.url_for('home.oauth2callback', _external=True)
    # flow.redirect_uri = flask.url_for('https://localhost:5000/callback/', _external=True)
    flow.redirect_uri = 'https://localhost:5000/callback/'

    authorization_response = flask.request.url
    flow.fetch_token(authorization_response=authorization_response)

    # Store the credentials in browser session storage, but for security: client_id, client_secret,
    # and token_uri are instead stored only on the backend server.
    credentials = flow.credentials
    flask.session['credentials'] = {
        'token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'granted_scopes': credentials.granted_scopes}

    credentials = credentials_to_dict(credentials)
    flask.session['credentials'] = credentials

    # Check which scopes user granted
    features = check_granted_scopes(credentials)
    flask.session['features'] = features
    return flask.redirect('/')

def revoke_credentials():
    if 'credentials' not in flask.session:
        return ('You need to <a href="/authorize">authorize</a> before ' +
            'testing the code to revoke credentials.')

    # Load client secrets from the server-side file.
    with open(CLIENT_SECRETS_FILE, 'r') as f:
        client_config = json.load(f)['web']

    # Load user-specific credentials from the session.
    session_credentials = flask.session['credentials']

    # Reconstruct the credentials object.
    credentials = google.oauth2.credentials.Credentials(
        refresh_token=session_credentials.get('refresh_token'),
        scopes=session_credentials.get('granted_scopes'),
        token=session_credentials.get('token'),
        client_id=client_config.get('client_id'),
        client_secret=client_config.get('client_secret'),
        token_uri=client_config.get('token_uri'))

    revoke = requests.post('https://oauth2.googleapis.com/revoke',
        params={'token': credentials.token},
        headers = {'content-type': 'application/x-www-form-urlencoded'})

    status_code = getattr(revoke, 'status_code')
    if status_code == 200:
        # Clear the user's session credentials after successful revocation
        if 'credentials' in flask.session:
            del flask.session['credentials']
            del flask.session['features']
        return('Credentials successfully revoked.' + print_index_table())
    else:
        return('An error occurred.' + print_index_table())