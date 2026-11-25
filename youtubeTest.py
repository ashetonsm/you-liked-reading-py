# -*- coding: utf-8 -*-

# Sample Python code for youtube.channels.list
# See instructions for running these code samples locally:
# https://developers.google.com/explorer-help/code-samples#python

import os

import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from google_auth_oauthlib.flow import InstalledAppFlow

scopes = ['https://www.googleapis.com/auth/youtube.readonly']

def main():
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    # os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

    api_service_name = 'youtube'
    api_version = 'v3'
    client_secrets_file = 'YouLikedReading_Credentials.json'

    flow = InstalledAppFlow.from_client_secrets_file(
        client_secrets_file,
        scopes)

    # The redirect_uri in google cloud HAS TO BE "http://localhost:8080/" EXACTLY
    # To avoid getting the following message:
    # "Error 400: redirect_uri_mismatch"
    # "Request details: redirect_uri=http://localhost:8080/ flowName=GeneralOAuthFlow "

    print(flow.oauth2session) #obj
    print(flow.client_type) #web
    # print(flow.client_config['redirect_uris'][1]) # our client secrets file
    # flow.redirect_uri=flow.client_config['redirect_uris'][1]
    flow.redirect_uri='https://localhost:8080/google-callback/'
    print(flow.redirect_uri)
    print(flow.code_verifier)
    print(flow.autogenerate_code_verifier)


    # Changed from 'credentials = flow.run_console()'
    credentials = flow.run_local_server(host='localhost',
        port=8080, 
        authorization_prompt_message='Poopoo peepee visit this URL to authorize this application: {url}', 
        success_message='The authentication flow has completed. You may close this window.', 
        open_browser=True)
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, credentials=credentials)

    request = youtube.channels().list(
        part='snippet,contentDetails,statistics',
        id='UC_x5XG1OV2P6uZZ5FSM9Ttw'
    )
    response = request.execute()

    print(response)

if __name__ == '__main__':
    main()