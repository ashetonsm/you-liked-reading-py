# -*- coding: utf-8 -*-

# Sample Python code for youtube.videos.list
# See instructions for running these code samples locally:
# https://developers.google.com/explorer-help/code-samples#python

import os

import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from google_auth_oauthlib.flow import InstalledAppFlow
from testVideoList import testVideos
from isodate import parse_duration
import datetime as dt

scopes = ["https://www.googleapis.com/auth/youtube.readonly"]

def main():
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    api_service_name = "youtube"
    api_version = "v3"
    client_secrets_file = "YouLikedReading_Credentials.json"
    import datetime
    # Get credentials and create an API client
    flow = InstalledAppFlow.from_client_secrets_file(
        client_secrets_file,
        scopes)
    credentials = flow.run_local_server()
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, credentials=credentials)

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

    readingQuote = '"...the average silent reading rate for adults in English is 238 words per minute (wpm) for non-fiction and 260 wpm for fiction." - (Brysbaert 2019)'
    print(readingQuote)
    print(f'This averages out to about 249 words per minute.')
    wordTotal = 249 * watchMinutes

    # I want to format the time to be more easily readable as days, hours, and minutes.
    hms = dt.timedelta(seconds=watchTime)
    
    # print('watch hours: ', hms.hours)
    # print('watch minutes: ', hms.minutes)
    # print('watch seconds: ', hms.seconds)

    print(f'So, you could have read {wordTotal} words in {watchMinutes} minutes.')

if __name__ == "__main__":
    main()