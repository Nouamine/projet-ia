from src.tools.vector_store import get_vector_store

def retrieve_context(question: str, num_chunks: int = 3) -> str:
    """
    Prend la question de l'utilisateur et va chercher les 3 passages les plus pertinents dans la base de données.
    """
    vector_store = get_vector_store()
    
    docs = vector_store.similarity_search(question, k=num_chunks)
    
    context = "\n\n---\n\n".join([doc.page_content for doc in docs])
    return context