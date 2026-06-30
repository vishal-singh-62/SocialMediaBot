from google.auth.transport.requests import Request
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def authenticate_youtube():
    
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials/client_secret.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    youtube = build(
        "youtube",
        "v3",
        credentials=creds
    )

    return youtube

def upload_video(
    video_path,
    title="Telegram Upload",
    privacy="private"
):
    youtube = authenticate_youtube()

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": "Uploaded by Social Media Assistant",
                "categoryId": "22"
            },
            "status": {
                "privacyStatus": privacy
            }
        },
        media_body=MediaFileUpload(
            video_path,
            resumable=True
        )
    )

    response = request.execute()

    return f"https://www.youtube.com/watch?v={response['id']}"