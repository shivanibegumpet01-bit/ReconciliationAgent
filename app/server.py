import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from agent import ask

app = FastAPI(title="Recon Agent")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return FileResponse(os.path.join(ROOT, "web", "index.html"))

@app.post("/ask")
def ask_endpoint(body: Question):
    q = body.question.strip()
    if not q or len(q) > 500:
        raise HTTPException(400, "Question must be 1 to 500 characters.")
    try:
        return {"answer": ask(q)}
    except Exception:
        raise HTTPException(503, "The model is unavailable (possibly rate limited). Try again shortly.")