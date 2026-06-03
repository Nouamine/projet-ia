from abc import ABC, abstractmethod

class BaseAgent(ABC):

    @abstractmethod
    def ask(self, question: str, thread_id: str = "default") -> str:
        """Pose une question à l'agent et retourne la réponse."""
        pass