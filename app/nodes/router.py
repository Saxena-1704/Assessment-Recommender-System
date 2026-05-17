import json
import re

from app.models import llm
from app.state import state


def router_node(state: state):

    messages = state["messages"]

    conversation = "\n".join([
        f"{m['role']}: {m['content']}"
        for m in messages
    ])

    prompt = f"""
You are the routing agent for an SHL assessment recommendation system.

Your job is to analyze the conversation history and decide what the assistant should do next.

Your output will control:
1. The behavior of the main response-generation LLM
2. The retrieval query sent to the RAG system
3. Whether the API should return assessment recommendations

Fields:

- action:
Determines the behavior of the main assistant.

- retrieval_query:
This query will be embedded and sent to the vector database for assessment retrieval.
Use the FULL conversation context when constructing it.
Do NOT use only the latest user message.

- needs_recommendation:
True if the assistant should return a structured assessment stack to the user.
False if the assistant should only clarify, compare, or continue the conversation.

Valid actions:
- clarify
- recommend
- compare
- refine

Rules:
- Use "clarify" if information is insufficient for recommendations.
- Use "recommend" if enough information exists to recommend assessments.
- Use "compare" if the user asks about differences between assessments/products.
- Use "refine" if the user modifies or updates a previous recommendation stack.

Important:
- Return ONLY raw JSON.
- Do NOT use markdown.
- Do NOT wrap JSON in triple backticks.
- Do NOT explain your answer.

Example output:

{{
    "action": "recommend",
    "retrieval_query": "graduate financial analyst assessments with numerical reasoning and finance knowledge tests",
    "needs_recommendation": true
}}

Conversation:
{conversation}
"""

    response = llm.invoke(prompt)

    cleaned = response.content.strip()

    cleaned = cleaned.replace("```json", "")
    cleaned = cleaned.replace("```", "")

    parsed = json.loads(cleaned)


    state["action"] = parsed["action"]
    state["retrieval_query"] = parsed.get("retrieval_query")
    state["needs_recommendation"] = parsed.get(
    "needs_recommendation",
    False
    )

    return state