import os
from pathlib import Path
import google_auth_oauthlib.flow
import googleapiclient.discovery
from googleapiclient.discovery import build
import googleapiclient.errors
from google_auth_oauthlib.flow import InstalledAppFlow
from .testVideoList import testVideos
from isodate import parse_duration
import datetime as dt
import flask

scopes = ["https://www.googleapis.com/auth/youtube.readonly"]

def get_authenticated_service():
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    api_service_name = "youtube"
    api_version = "v3"
    print("flask.session in getLiked:", flask.session.get('credentials'))
    credentials = flask.session.get('credentials')
    
     	
    # build(serviceName, version, http=None, discoveryServiceUrl=DISCOVERY_URI, 
    #       developerKey=None, model=None, requestBuilder=HttpRequest, credentials=None, 
    #       cache_discovery=True, cache=None, client_options=None, adc_cert_path=None, 
    #       adc_key_path=None, num_retries=1)
    # Construct a Resource for interacting with an API.
    # credentials: oauth2client.Credentials or google.auth.credentials.Credentials, 
    # credentials to be used for authentication. 
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, credentials=credentials)
    return youtube

def calculate_liked_videos(youtube):
    request = youtube.videos().list(
        part="id,snippet,contentDetails",
        myRating="like"
    )
    response = request.execute()
    allVideos = response['items']

    # For testing
    # allVideos = testVideos

    # Set initial watchTime to 0 seconds
    watchTime = 0
    for video in allVideos:
        watchTime = watchTime + parse_duration(video['contentDetails']['duration']).total_seconds()

    print('Total watch time in seconds: ', watchTime)
    watchMinutes = (watchTime/60)
    print('Total watch time in minutes: ', watchMinutes)

    wordTotal = 249 * watchMinutes

    # I want to format the time to be more easily readable as days, hours, and minutes.
    hms = dt.timedelta(seconds=watchTime)
    
    # print('watch hours: ', hms.hours)
    # print('watch minutes: ', hms.minutes)
    # print('watch seconds: ', hms.seconds)


    return [wordTotal, watchMinutes]

if __name__ == "__main__":
    main()