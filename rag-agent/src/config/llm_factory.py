from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings import OllamaEmbeddings

def get_llm():
    """
    Initialise le "cerveau" qui va lire le texte et générer la réponse.
    On pointe vers le serveur Ollama local.
    """
    return ChatOllama(
        model="llama3.2",
        base_url="http://localhost:11434",
        temperature=0.1 
    )

def get_embeddings():
    """
    Initialise le traducteur qui transforme les phrases du PDF en vecteurs mathématiques.
    Indispensable pour faire la recherche sémantique.
    """
    return OllamaEmbeddings(
        model="nomic-embed-text",
        base_url="http://localhost:11434"
    )