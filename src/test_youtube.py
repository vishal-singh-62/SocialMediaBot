from services.youtube import authenticate_youtube
from googleapiclient.http import MediaFileUpload

youtube = authenticate_youtube()

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": "My First Automated Upload",
            "description": "Uploaded using Python",
            "categoryId": "22"
        },
        "status": {
            "privacyStatus": "private"
        }
    },
    media_body=MediaFileUpload(
        "uploads/AgADHyEAAiUl-VU.mp4",
        resumable=True
    )
)

response = request.execute()

print("✅ Upload Successful!")
print(
    f"https://www.youtube.com/watch?v={response['id']}"
)