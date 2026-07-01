from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from agent import chat

app = FastAPI(
    title="SHL Assessment Recommendation API"
)

#Request Models

class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


#Health Check

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


#Chat Endpoint 

@app.post("/chat")
def chat_api(request: ChatRequest):

    messages = [
        {
            "role": m.role,
            "content": m.content
        }
        for m in request.messages
    ]

    return chat(messages)