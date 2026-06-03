from langchain_community.vectorstores import Chroma
from src.config.llm_factory import get_embeddings

DB_DIR = "./data/chroma_db"

def get_vector_store():
    """
    Ouvre la connexion à la base de données vectorielle ChromaDB.
    """
    return Chroma(
        persist_directory=DB_DIR,
        embedding_function=get_embeddings()
    )

def add_documents_to_db(chunks):
    """
    Prend les morceaux de texte du PDF et les injecte dans la base de données.
    """
    vector_store = get_vector_store()
    vector_store.add_documents(chunks)