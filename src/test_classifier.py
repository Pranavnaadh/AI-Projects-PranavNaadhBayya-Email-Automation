from classifier_agent import classify_email

subject = "Need help resetting my password"
body = "Hi team, I'm unable to log in to my account. Please assist."

category = classify_email(subject, body)
print("Predicted Category:", category)
