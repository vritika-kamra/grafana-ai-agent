from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

# ===== CONFIG =====
GRAFANA_URL = "http://10.41.72.104:3001"
GRAFANA_TOKEN = os.getenv("GRAFANA_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    prompt = f"""
You are an AI assistant inside Grafana.
User message: {req.message}

Respond with a helpful explanation or Grafana action suggestion.
"""

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama3-70b-8192",
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    answer = response.json()["choices"][0]["message"]["content"]
    return {"reply": answer}
