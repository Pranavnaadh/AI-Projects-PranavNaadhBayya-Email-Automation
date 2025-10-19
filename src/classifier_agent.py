from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")

def classify_email(subject: str, body: str) -> str:
    """Use OpenAI to classify emails into Support, Sales, Spam, or General."""
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, api_key=openai_key)

    prompt = ChatPromptTemplate.from_template("""
    You are an email classification assistant.
    Classify the following email into one of these categories:
    - Support
    - Sales
    - Spam
    - General

    Subject: {subject}
    Body: {body}

    Reply with only the category name.
    """)

    response = llm.invoke(prompt.format(subject=subject, body=body))
    return response.content.strip()
