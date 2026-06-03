import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from src.router.classifier import determine_route

load_dotenv()

app = FastAPI(title="Supervisor Agent (Le Chef d'Orchestre)", version="1.0")

class QueryModel(BaseModel):
    question: str
    thread_id: str = "default"

RAG_URL = os.getenv("RAG_AGENT_URL", "http://localhost:8000/ask")
DIRECT_URL = os.getenv("DIRECT_AGENT_URL", "http://localhost:8001/ask")

@app.post("/ask")
async def ask_supervisor(query: QueryModel):
    # 1. Le routeur réfléchit : RAG ou DIRECT ?
    destination = determine_route(query.question)
    
    # 2. On choisit la bonne URL
    target_url = RAG_URL if destination == "RAG" else DIRECT_URL
    
    print(f"\n[SUPERVISOR] Question : '{query.question}'")
    print(f"[SUPERVISOR] Décision de routage : ---> {destination} Agent\n")
    
    # 3. LE SECRET EST ICI : timeout=None (patience infinie)
    async with httpx.AsyncClient(timeout=None) as client:
        try:
            response = await client.post(
                target_url, 
                json={"question": query.question, "thread_id": query.thread_id}
            )
            response.raise_for_status()
            data = response.json()
            
            return {
                "supervisor_route": destination,
                "agent_response": data["answer"],
                "thread_id": data["thread_id"]
            }
            
        except httpx.RequestError as e:
            raise HTTPException(status_code=500, detail=f"Erreur de communication avec l'agent {destination} : {str(e)}")