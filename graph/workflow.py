from langgraph.graph import StateGraph, END
from agents.writer import writer_node
from agents.editor import editor_node
from agents.critic import critic_node
from agents.research import research_node

from typing import TypedDict
from agents.writer import writer_node

class State(TypedDict):
    topic: str
    research: str
    content: str
    edited_content: str
    score: int
    iteration: int

def build_graph():
    graph = StateGraph(State)

    graph.add_node("writer", writer_node)
    graph.add_node("editor", editor_node)
    graph.add_node("critic", critic_node)
    graph.add_node("rewrite", rewrite_node)

    graph.set_entry_point("writer")

    graph.add_edge("writer", "editor")
    graph.add_edge("editor", "critic")

    # 🔥 conditional routing
    graph.add_conditional_edges(
        "critic",
        should_continue,
        {
            "end": END,
            "rewrite": "writer"
        }
    )

    graph.add_edge("rewrite", "writer")

    return graph.compile()


def should_continue(state):
    score = state.get("score", 0)
    iteration = state.get("iteration", 0)

    print(f"\n🔁 [ROUTER] score={score}, iteration={iteration}")

    if score >= 8:
        print("🟢 END condition met")
        return "end"

    if iteration >= 3:
        print("🟡 max iteration reached")
        return "end"
    
    print("🔁 REWRITE triggered")
    return "rewrite"

def rewrite_node(state):
    return {
        "iteration": state.get("iteration", 0) + 1
    }