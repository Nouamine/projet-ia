from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver 
from src.graph.state import RAGState
from src.graph.nodes import retrieve_node, generate_node

def build_graph():
    workflow = StateGraph(RAGState)
    
    workflow.add_node("retriever", retrieve_node)
    workflow.add_node("generator", generate_node)
    
    workflow.add_edge(START, "retriever")
    workflow.add_edge("retriever", "generator")
    workflow.add_edge("generator", END)
    
    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)

rag_app = build_graph()