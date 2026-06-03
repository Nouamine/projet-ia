from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from src.graph.state import DirectState
from src.prompts.direct_prompt import DIRECT_SYSTEM_PROMPT
from src.config.llm_factory import get_llm


def direct_node(state: DirectState) -> dict:
    """
    Node unique : répond directement avec le LLM.
    Pas de recherche dans des documents.
    """
    llm = get_llm()

    history = state.get("messages", [])
    system_msg = SystemMessage(content=DIRECT_SYSTEM_PROMPT)
    human_msg = HumanMessage(content=state["question"])

    response = llm.invoke([system_msg] + history + [human_msg])

    return {
        "answer": response.content,
        "messages": [
            HumanMessage(content=state["question"]),
            AIMessage(content=response.content),
        ],
    }