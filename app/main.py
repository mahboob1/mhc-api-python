from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router
from pydantic import BaseModel
from datetime import datetime
import os
from google import genai

app = FastAPI()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
# models = client.models.list()
# for m in models:
#     print(m.name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # lock down later
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

class AgentRequest(BaseModel):
    prompt: str

@app.post("/agent/run")
def run_agent(req: AgentRequest):
    response = client.models.generate_content(
        model="models/gemini-flash-latest",  # future-proof model
        contents=req.prompt
    )
    
    return {
        "input": req.prompt,
        "output": response.text
    }