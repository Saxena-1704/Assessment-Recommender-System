# schemas.py

from typing import List, Optional
from pydantic import BaseModel


# ============================================
# MESSAGE SCHEMA
# ============================================

class Message(BaseModel):
    role: str
    content: str


# ============================================
# CHAT REQUEST
# ============================================

class ChatRequest(BaseModel):
    messages: List[Message]


# ============================================
# RECOMMENDATION SCHEMA
# ============================================

class Recommendation(BaseModel):
    name: str
    url: str


# ============================================
# CHAT RESPONSE
# ============================================

class ChatResponse(BaseModel):
    reply: str
    recommendations: Optional[List[Recommendation]] = None
    end_of_conversation: bool