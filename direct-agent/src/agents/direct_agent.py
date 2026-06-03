from src.agents.base import BaseAgent
from src.graph.graph import direct_app


class DirectAgent(BaseAgent):

    def ask(self, question: str, thread_id: str = "default") -> str:
        initial_state = {
            "question": question,
            "messages": [],
        }

        config = {"configurable": {"thread_id": thread_id}}

        result = direct_app.invoke(initial_state, config=config)

        return result["answer"]