from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agents.direct_agent import DirectAgent

app = FastAPI(title="Direct Agent", version="1.0")
agent = DirectAgent()


class QueryModel(BaseModel):
    question: str
    thread_id: str = "default"


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "agent": "direct",
        "message": "Direct Agent opérationnel"
    }


@app.post("/ask")
async def ask(query: QueryModel):
    if not query.question.strip():
        raise HTTPException(
            status_code=400,
            detail="La question ne peut pas être vide"
        )

    answer = agent.ask(query.question, thread_id=query.thread_id)

    return {
        "agent": "direct",
        "question": query.question,
        "answer": answer,
        "thread_id": query.thread_id,
    }