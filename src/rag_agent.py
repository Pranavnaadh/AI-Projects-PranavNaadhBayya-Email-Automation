from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")

def generate_reply(subject: str, body: str, category: str) -> str:
    """Generate a short professional reply based on the email category."""
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.4, api_key=openai_key)

    prompt = ChatPromptTemplate.from_template("""
    You are an intelligent customer support AI.
    Given an email and its category, write a short, polite, and context-aware reply.

    Category: {category}
    Subject: {subject}
    Email Body: {body}

    Your reply should sound natural and professional.
    """)

    response = llm.invoke(prompt.format(subject=subject, body=body, category=category))
    return response.content.strip()
