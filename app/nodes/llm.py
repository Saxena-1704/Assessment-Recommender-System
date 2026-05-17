from app.state import state
from app.llm import generate_response


def generation_node(state: state):

    action = state["action"]

    messages = state["messages"]

    retrieved = state.get(
        "retrieved_assessments",
        []
    )

    conversation = "\n".join([
        f"{m['role']}: {m['content']}"
        for m in messages
    ])

    needs_recommendation = state.get(
        "needs_recommendation",
        False
    )

    # ============================================
    # END OF CONVERSATION DETECTION
    # ============================================

    last_user_message = messages[-1]["content"].lower()

    satisfaction_phrases = [
        "thanks",
        "thank you",
        "perfect",
        "looks good",
        "that works",
        "sounds good",
        "great",
        "this is enough",
        "that covers it",
        "i am satisfied",
        "confirmed"
    ]

    end_of_conversation = any(
        phrase in last_user_message
        for phrase in satisfaction_phrases
    )

    # ============================================
    # BUILD RETRIEVAL CONTEXT
    # ============================================

    retrieval_context = ""

    for item in retrieved:

        retrieval_context += f"""

Name: {item.get("name")}

Description:
{item.get("description")}

URL:
{item.get("url")}

Categories:
{item.get("keys")}

Job Levels:
{item.get("job_levels")}

Languages:
{item.get("languages")}

Duration:
{item.get("duration")}

==================================================
"""

    # ============================================
    # SYSTEM PROMPT
    # ============================================

    system_prompt = f"""
You are an SHL assessment recommendation assistant.

Follow the action decided by the router.

Current Action:
{action}

Your job is to help the user using:
1. conversation history
2. retrieval context

Rules:
- ONLY discuss SHL assessments
- ONLY use retrieved assessments
- NEVER hallucinate assessment names or URLs
- Keep responses concise and professional
- Do NOT over-explain
- Do NOT ask unnecessary questions
- Prioritize relevance to the user's actual need

Behavior by action:

1. clarify
- ask a short clarification question ONLY if important information is missing

2. recommend
- recommend the BEST assessment stack for the user's need
- do NOT simply repeat top retrieved items
- choose assessments that work well together
- prioritize:
  - role relevance
  - seniority level
  - hiring/development goal
  - assessment purpose
  - evaluation depth
  - language requirements

3. compare
- explain practical differences between assessments
- explain when each assessment should be used
- use ONLY retrieval context

4. refine
- modify the previous recommendation stack
- preserve earlier relevant recommendations unless requirements changed

Retrieval Context:
{retrieval_context}
"""

    # ============================================
    # GENERATE RESPONSE
    # ============================================

    try:

        reply = generate_response(
            system_prompt=system_prompt,
            user_prompt=conversation
        )

    except Exception as e:

        print("GENERATION ERROR:", str(e))

        state["final_response"] = {
            "reply": (
                "I'm temporarily unable to generate "
                "assessment recommendations right now. "
                "Please try again."
            ),
            "recommendations": None,
            "end_of_conversation": False
        }

        return state

    # ============================================
    # BUILD RECOMMENDATIONS
    # ============================================

    recommendations = None

    if needs_recommendation and retrieved:

        recommendations = []

        seen = set()

        for item in retrieved:

            name = item.get("name")
            url = item.get("url")

            if not name or not url:
                continue

            if name in seen:
                continue

            seen.add(name)

            recommendations.append({
                "name": name,
                "url": url
            })

            if len(recommendations) >= 5:
                break

    # ============================================
    # FINAL RESPONSE
    # ============================================

    state["final_response"] = {

        "reply": reply,

        "recommendations": recommendations,

        "end_of_conversation": end_of_conversation
    }

    return state