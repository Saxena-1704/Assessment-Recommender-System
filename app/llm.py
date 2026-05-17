import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from app.models import llm


# ============================================
# LOAD ENV VARIABLES
# ============================================

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# ============================================
# INITIALIZE LLM
# ============================================



# ============================================
# GENERATE RESPONSE
# ============================================

def generate_response(system_prompt: str, user_prompt: str):

    messages = [
        ("system", system_prompt),
        ("human", user_prompt)
    ]

    response = llm.invoke(messages)

    return response.content