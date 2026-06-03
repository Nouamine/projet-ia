from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from src.graph.state import RAGState
from src.tools.retriever import retrieve_context
from src.prompts.rag_prompt import RAG_SYSTEM_PROMPT
from src.config.llm_factory import get_llm

def retrieve_node(state: RAGState) -> dict:
    question = state["question"]
    found_context = retrieve_context(question)
    return {"context": found_context}

def generate_node(state: RAGState) -> dict:
    llm = get_llm()

    history = state.get("messages", [])
    system_msg = SystemMessage(
        content=RAG_SYSTEM_PROMPT.format(context=state["context"])
    )
    human_msg = HumanMessage(content=state["question"])

    response = llm.invoke([system_msg] + history + [human_msg])

    return {
        "answer": response.content,
        "messages": [                          
            HumanMessage(content=state["question"]),
            AIMessage(content=response.content)
        ]
    }