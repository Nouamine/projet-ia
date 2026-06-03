from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
def load_and_split_pdf(file_path: str):
    """
    Prend un fichier PDF, le lit, et le découpe en petits morceaux.
    Le LLM ne peut pas lire un livre entier d'un coup, on doit lui donner des "chunks" (morceaux).
    """
    # 1. On lit le PDF
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # 2. On découpe le texte
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,   
        chunk_overlap=50   
    )

    chunks = text_splitter.split_documents(documents)
    return chunks