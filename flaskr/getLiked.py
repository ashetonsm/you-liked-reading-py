import os
from pathlib import Path
from flask import redirect, session
import google_auth_oauthlib
from googleapiclient.discovery import build
from isodate import parse_duration

SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
API_SERVIVE_NAME = "youtube"
API_VERSION = "v3"
CLIENT_SECRETS_FILE = Path(__file__).with_name('YouLikedReading_Credentials.json')

def get_authenticated_service():
    # Get credentials and create an API client. This is a web app and you can't use InstalledAppFlow.
    # Do not change this import.
    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        SCOPES,
        autogenerate_code_verifier=True)
    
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
        login_hint='hint@example.com',
        # Optional, set prompt to 'consent' will prompt the user for consent
        prompt='consent')
    session['state'] = state
    session['code_verifier'] = flow.code_verifier
    session.modified = True
    print("session['code_verifier'] from get_authenticated_service():", session['code_verifier'])
    return redirect(authorization_url), session['state'], session['code_verifier']

def calculate_liked_videos(creds):
    wordTotal = 0
    watchMinutes = 0
    youtube = build(
            API_SERVIVE_NAME, API_VERSION, credentials=creds)
    print("youtube:", youtube)
    request = youtube.videos().list(
        part="id,snippet,contentDetails",
        myRating="like"
    )
    response = request.execute()
    allVideos = response.get('items')
    # print("allVideos:", allVideos)

    # Set initial watchTime to 0 seconds
    watchTime = 0
    for video in allVideos:
        watchTime = watchTime + parse_duration(video['contentDetails']['duration']).total_seconds()

    print('Total watch time in seconds: ', watchTime)
    watchMinutes = (watchTime/60)
    print('Total watch time in minutes: ', watchMinutes)

    wordTotal = 249 * watchMinutes

    return [wordTotal, watchMinutes]

if __name__ == "__main__":
    main()