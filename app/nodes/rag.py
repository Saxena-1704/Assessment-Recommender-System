# rag_node.py

from app.state import state
from app.models import embedding_model, qdrant_client


# ============================================
# QDRANT CONFIG
# ============================================

COLLECTION_NAME = "shl_assessments"


# ============================================
# RAG NODE
# ============================================

def rag_node(state: state):

    retrieval_query = state.get("retrieval_query")

    # ----------------------------------------
    # NO QUERY
    # ----------------------------------------

    if not retrieval_query:

        state["retrieved_assessments"] = []

        return state

    try:

        # ----------------------------------------
        # CREATE QUERY EMBEDDING
        # ----------------------------------------

        query_vector = embedding_model.encode(
            retrieval_query
        ).tolist()

        # ----------------------------------------
        # SEARCH QDRANT
        # ----------------------------------------

        results = qdrant_client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=15
        ).points

        # ----------------------------------------
        # EXTRACT PAYLOADS
        # ----------------------------------------

        retrieved = []

        for result in results:

            payload = result.payload

            retrieved.append({

                "name": payload.get("name"),

                "url": payload.get("url"),

                "description": payload.get("description"),

                "job_levels": payload.get("job_levels"),

                "languages": payload.get("languages"),

                "duration": payload.get("duration"),

                "keys": payload.get("keys")

            })

        # ----------------------------------------
        # UPDATE STATE
        # ----------------------------------------

        state["retrieved_assessments"] = retrieved

        return state

    except Exception as e:

        print("RAG ERROR:", str(e))

        # graceful fallback

        state["retrieved_assessments"] = []

        return state