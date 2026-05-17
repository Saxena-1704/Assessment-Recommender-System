import os

from dotenv import load_dotenv

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

from langchain_openai import ChatOpenAI


# ============================================
# LOAD ENV VARIABLES
# ============================================

load_dotenv()


# ============================================
# ENV VARIABLES
# ============================================

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# ============================================
# EMBEDDING MODEL
# ============================================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ============================================
# QDRANT CLIENT
# ============================================

qdrant_client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)


# ============================================
# LLM
# ============================================

llm = ChatOpenAI(
    model="llama-3.3-70b-versatile",
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
    temperature=0.2
)