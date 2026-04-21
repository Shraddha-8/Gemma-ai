from fastapi import APIRouter
from model import ask_model

router = APIRouter()

@router.post("/ask")
def ask(prompt: str):
    result = ask_model(prompt)
    return {"response": result}


#["--directory", "/Users/mindpath/Desktop/Gemma2.0", "run", "mcp_server.py"]
