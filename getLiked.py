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


scopes = ["https://www.googleapis.com/auth/youtube.readonly"]

def main():
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    api_service_name = "youtube"
    api_version = "v3"
    client_secrets_file = "YouLikedReading_Credentials.json"

    # # Get credentials and create an API client
    # flow = InstalledAppFlow.from_client_secrets_file(
    #     client_secrets_file,
    #     scopes)
    # credentials = flow.run_local_server()
    # youtube = googleapiclient.discovery.build(
    #     api_service_name, api_version, credentials=credentials)

    # request = youtube.videos().list(
    #     part="id,snippet,contentDetails",
    #     myRating="like"
    # )
    # response = request.execute()

    # Where: "snippet"."publishedAt" (Format: "2026-11-18T02:56:13Z") < specified time
    # Take: "contentDetails"."duration" (Format: "PT1M56S") and add them all

    # print(response)
    # allVideos = response['items']
    allVideos = testVideos

    # You could filter videos by length here
    # filteredVideos = filter(lambda video: video['contentDetails']['duration'] != 'PT2M38S', allVideos)
    # print(list(filteredVideos))

    # Set initial watchTime to 0 seconds
    watchTime = parse_duration('PT0S')
    for video in allVideos:
        print('Original Duration: ', video['contentDetails']['duration'])
        print('Converted timedelta from Duration: ', parse_duration(video['contentDetails']['duration']))
        watchTime = watchTime + parse_duration(video['contentDetails']['duration'])

    print('Total watch time: ', watchTime)

if __name__ == "__main__":
    main()