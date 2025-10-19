from src.gmail_service import get_gmail_service
from email.mime.text import MIMEText
import base64

def send_reply(to, subject, body):
    """
    Sends an email reply using Gmail API.
    """
    try:
        service = get_gmail_service()

        message = MIMEText(body)
        message["to"] = to
        message["subject"] = "Re: " + subject

        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")
        msg = {"raw": raw_message}

        sent = service.users().messages().send(userId="me", body=msg).execute()
        print(f"✅ Sent reply to {to} | Message ID: {sent['id']}")
    except Exception as e:
        print(f"❌ Error sending reply to {to}: {e}")
