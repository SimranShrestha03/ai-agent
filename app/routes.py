from fastapi import APIRouter
from app.ai import ask_ai

router = APIRouter()

@router.get("/ask")
def ask(question: str):
    return {"answer": ask_ai(question)}
