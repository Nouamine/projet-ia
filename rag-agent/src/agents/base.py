from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """
    Contrat de base. Si on crée d'autres agents plus tard, 
    ils devront tous avoir une méthode 'ask'.
    """
    @abstractmethod
    def ask(self, question: str) -> str:
        pass