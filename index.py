import os
from openai import OpenAI
from fastapi import FastAPI, HTTPException, Query
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client using OpenAI SDK
client = OpenAI(
    api_key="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"
    base_url="https://api.groq.com/openai/v1",
)

app = FastAPI(
    title="SHOFI-CODEX AI API",
    version="1.0.0",
    description="AI Chat API powered by Groq"
)

@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "SHOFI'S AI API is running!",
        "endpoint": "/api/ai/gpt?q=Hello"
    }

@app.get("/api/ai/gpt")
async def gpt_endpoint(
    q: str = Query(..., description="Your question or prompt")
):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant. Always reply in the same language as the user."
                },
                {
                    "role": "user",
                    "content": q
                }
            ],
            temperature=0.7,
            max_tokens=1024,
        )

        reply = response.choices[0].message.content.strip()

        return {
            "creator": "shofi codex",
            "status": True,
            "question": q,
            "reply": f"I'm shofi's Ai, {reply}"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
