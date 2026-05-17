from app.nodes.llm import generation_node
from app.nodes.rag import rag_node
from app.nodes.router import router_node
from app.state import state

from langgraph.graph import StateGraph, START, END



def route_after_router(state: state):

    if state["action"] in ["recommend", "compare"]:
        return "rag_node"

    return "generation_node"


def get_compiled_graph():
    builder = StateGraph(state)


    builder.add_node("router", router_node)
    builder.add_node("rag", rag_node)
    builder.add_node("generation_node", generation_node)


    builder.add_edge(START, "router")
    builder.add_edge("router", "rag")
    builder.add_edge("rag", "generation_node")
    builder.add_edge("generation_node", END)

    graph = builder.compile()
    return graph

