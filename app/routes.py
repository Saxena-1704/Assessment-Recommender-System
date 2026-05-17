# routes.py

from fastapi import APIRouter, HTTPException

from app.schemas import (
    ChatRequest,
    ChatResponse
)

from app.graph import   get_compiled_graph
router = APIRouter()


# ============================================
# HEALTH ENDPOINT
# ============================================

@router.get("/health")
def health():

    return {
        "status": "ok"
    }


# ============================================
# CHAT ENDPOINT
# ============================================

@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    try:

        # ------------------------------------
        # INITIAL GRAPH STATE
        # ------------------------------------

        initial_state = {
            "messages": [
                message.model_dump()
                for message in request.messages
            ],

            "action": "clarify",

            "retrieval_query": None,

            "retrieved_assessments": [],

            "needs_recommendation": False,

            "final_response": None
        }

        # ------------------------------------
        # RUN GRAPH
        # ------------------------------------
        graph = get_compiled_graph()
        result = graph.invoke(initial_state)

        # ------------------------------------
        # RETURN FINAL RESPONSE
        # ------------------------------------

        return result["final_response"]

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )