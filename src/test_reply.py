from classifier_agent import classify_email
from rag_agent import generate_reply

subject = "Need help resetting my password"
body = "Hi team, I'm unable to log in to my account. Please assist."

category = classify_email(subject, body)
print("Predicted Category:", category)

reply = generate_reply(subject, body, category)
print("\nGenerated Reply:\n", reply)
