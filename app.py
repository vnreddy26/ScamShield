from fastapi import FastAPI
from pydantic import BaseModel
from rag_engine import analyze_scam

app = FastAPI()

class QuestionRequest(BaseModel):
    question : str

@app.post("/verify")
async def scamcheck(request : QuestionRequest):
    answer = analyze_scam(request.question)

    return{"answer": answer['response']}