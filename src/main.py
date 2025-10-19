from fastapi import FastAPI
from pydantic import BaseModel
from src.classifier_agent import classify_email
from src.rag_agent import generate_reply



app = FastAPI(title="AI Email Automation System")

class EmailRequest(BaseModel):
    subject: str
    body: str

@app.get("/")
def root():
    return {"message": "AI Email Automation System is running!"}

@app.post("/classify")
def classify(req: EmailRequest):
    """Classify an email into Support, Sales, Spam, or General."""
    category = classify_email(req.subject, req.body)
    return {"subject": req.subject, "category": category}

@app.post("/reply")
def reply(req: EmailRequest):
    """Classify email and generate a context-aware reply."""
    category = classify_email(req.subject, req.body)
    reply_text = generate_reply(req.subject, req.body, category)
    return {
        "subject": req.subject,
        "category": category,
        "generated_reply": reply_text
    }
