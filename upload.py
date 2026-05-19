import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/documents"]

def get_credentials():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return creds

def create_doc_with_text(title, text):
    creds = get_credentials()
    service = build("docs", "v1", credentials=creds)

    document = service.documents().create(
        body={"title": title}
    ).execute()

    document_id = document["documentId"]

    requests = [
        {
            "insertText": {
                "location": {
                    "index": 1
                },
                "text": text
            }
        }
    ]

    service.documents().batchUpdate(
        documentId=document_id,
        body={"requests": requests}
    ).execute()

    print("作成完了")
    print("URL:", f"https://docs.google.com/document/d/{document_id}/edit")

if __name__ == "__main__":
    create_doc_with_text(
        "Pythonで作成したドキュメント",
        "こんにちは。\nGoogle Docs APIで作成した文章です。"
    )