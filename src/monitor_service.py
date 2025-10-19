import time
from src.gmail_service import get_unread_emails
from src.classifier_agent import classify_email
from src.auto_reply import send_reply

def monitor_inbox(interval=60):
    print("Monitoring Gmail inbox... (Ctrl+C to stop)\n")
    while True:
        try:
            emails = get_unread_emails()[:2]
            if emails:
                print(f"Found {len(emails)} unread email(s).\n")
                for email in emails:
                    if isinstance(email, dict):
                        subject = email.get("subject", "No Subject")
                        body = email.get("body", "No Body")
                        sender = email.get("from", None)

                        print(f"Subject: {subject}")
                        label = classify_email(subject, body)
                        print(f" → Classified as: {label}\n")

                        if sender:
                            # Choose reply text based on classification
                            if label.lower() == "support":
                                reply_text = (
                                    "Hi there, thank you for contacting Support. "
                                    "We’ve received your request and our team will respond shortly."
                                )
                            elif label.lower() == "sales":
                                reply_text = (
                                    "Hello, thanks for your interest in our services! "
                                    "Our sales team will reach out with details soon."
                                )
                            else:
                                reply_text = (
                                    "Hi, thank you for your email. "
                                    "We’ve received your message and will get back soon."
                                )

                            send_reply(sender, subject, reply_text)
                        else:
                            print("⚠️ Skipping — no sender found.\n")
            else:
                print("No new unread emails.\n")
        except Exception as e:
            print(f"Error while monitoring: {e}\n")
        
        time.sleep(interval)

if __name__ == "__main__":
    monitor_inbox(120)
