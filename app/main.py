from fastapi import FastAPI
from pydantic import BaseModel

from app.graph import app_graph

app = FastAPI()


class QueryRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QueryRequest):

    result = app_graph.invoke({
        "question": request.question
    })

    return {
        "answer": result["answer"]
    }