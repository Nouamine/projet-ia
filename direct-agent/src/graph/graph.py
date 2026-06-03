from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from src.graph.state import DirectState
from src.graph.nodes import direct_node


def build_direct_graph():
    """
    Flux simple :
    START → direct → END
    """
    builder = StateGraph(DirectState)

    builder.add_node("direct", direct_node)

    builder.add_edge(START, "direct")
    builder.add_edge("direct", END)

    memory = MemorySaver()
    return builder.compile(checkpointer=memory)


direct_app = build_direct_graph()