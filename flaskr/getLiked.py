import json
import os
from pathlib import Path
from flask import redirect
import flask
import google_auth_oauthlib.flow
import googleapiclient.discovery
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import googleapiclient.errors
from google_auth_oauthlib.flow import InstalledAppFlow
from .testVideoList import testVideos
from isodate import parse_duration
import datetime as dt
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
CLIENT_SECRETS_FILE = Path(__file__).with_name("YouLikedReading_Credentials.json")
API_SERVICE_NAME = "youtube"
API_VERSION = "v3"


def get_authenticated_service():
    # Delete this for production
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.json"):
        print("Token.json exists")
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        print("No creds or creds not valid in token file")
        if creds and creds.expired and creds.refresh_token:
            print("creds expired. Refreshing token with refresh(Request()).")
            creds.refresh(Request())
        else:
            print("Building new creds from flow")
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRETS_FILE, SCOPES)
            flow.redirect_uri = "https://localhost:5000/callback/"

            authorization_url, state = flow.authorization_url(
                access_type="offline", include_granted_scopes="true", prompt="consent"
            )            
            return redirect(authorization_url), state

    print("creds from get_authenticated_service:", creds)
    return

    # try:
    #     # Save the credentials for the next run
    #     # with open("token.json", "w") as token:
    #     #     first_char = token.read(1)
    #     #     token.write(creds.to_json())
    #     service = build(API_SERVICE_NAME, API_VERSION, credentials=creds)

    #     # Call the YouTube API
    #     results = calculate_liked_videos(service)

    #     if not results:
    #         print("No results events found.")
    #         return

    #     # Prints the start and name of the next 10 events
    #     for result in results:
    #         print(result)

    # except googleapiclient.errors.HttpError as error:
    #     print(f"An error occurred: {error}")


def calculate_liked_videos(youtube):

    request = youtube.videos().list(part="id,snippet,contentDetails", myRating="like")
    response = request.execute()
    allVideos = response["items"]

    # For testing
    # allVideos = testVideos

    # Set initial watchTime to 0 seconds
    watchTime = 0
    for video in allVideos:
        watchTime = (
            watchTime
            + parse_duration(video["contentDetails"]["duration"]).total_seconds()
        )

    print("Total watch time in seconds: ", watchTime)
    watchMinutes = watchTime / 60
    print("Total watch time in minutes: ", watchMinutes)

    wordTotal = 249 * watchMinutes

    # I want to format the time to be more easily readable as days, hours, and minutes.
    hms = dt.timedelta(seconds=watchTime)

    # print('watch hours: ', hms.hours)
    # print('watch minutes: ', hms.minutes)
    # print('watch seconds: ', hms.seconds)

    return [wordTotal, watchMinutes]


if __name__ == "__main__":
    main()
