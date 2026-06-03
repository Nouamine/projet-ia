import os
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from src.agents.rag_agent import RAGAgent
from src.tools.document_loader import load_and_split_pdf
from src.tools.vector_store import add_documents_to_db

app = FastAPI(title="Agent RAG Local")
agent = RAGAgent()

os.makedirs("./data/documents", exist_ok=True)

class QueryModel(BaseModel):
    question: str
    thread_id: str = "default" 

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = f"./data/documents/{file.filename}"
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
        
    chunks = load_and_split_pdf(file_path)
    
    if not chunks:
        return {"message": "Erreur : Aucun texte lisible n'a été trouvé dans le PDF."}

    add_documents_to_db(chunks)
    
    return {"status": "success", "message": f"Le document {file.filename} est mémorisé !"}

@app.post("/ask")
async def ask_question(query: QueryModel):
    answer = agent.ask(query.question, thread_id=query.thread_id)
    return {"question": query.question, "answer": answer, "thread_id": query.thread_id}