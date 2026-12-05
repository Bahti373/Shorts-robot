import os
import json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

def upload_short(video_path: str, title: str, description: str, privacy_status: str = "private") -> str:
    token_json = os.getenv("YOUTUBE_TOKEN_JSON")
    if not token_json:
        raise ValueError("Не найден секрет YOUTUBE_TOKEN_JSON в настройках GitHub.")
        
    creds_data = json.loads(token_json)
    credentials = Credentials.from_authorized_user_info(creds_data)
    youtube = build("youtube", "v3", credentials=credentials)

    body = {
        "snippet": {
            "title": title[:100],
            "description": description,
            "tags": ["Shorts", "YouTubeShorts"],
            "categoryId": "22"
        },
        "status": {
            "privacyStatus": privacy_status,
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(video_path, chunksize=-1, resumable=True, mimetype="video/mp4")
    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )

    response = None
    while response is None:
        status, response = request.next_chunk()

    return response.get("id")
