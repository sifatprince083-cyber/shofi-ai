import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from openai import AsyncOpenAI

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("GROQ_API_KEY") or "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",
    base_url="https://api.groq.com/openai/v1",
)

app = FastAPI(
    title="SHOFI-CODEX AI API",
    version="1.0.0",
    description="AI Chat API powered by Groq",
)


@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "SHOFI'S AI API is running!",
        "endpoint": "/api/ai/gpt?q=Hello",
    }


@app.get("/api/ai/gpt")
async def gpt_endpoint(
    q: str = Query(..., description="Your question or prompt")
):
    try:
        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant. Always reply in the same language as the user.",
                },
                {
                    "role": "user",
                    "content": q,
                },
            ],
            temperature=0.7,
            max_tokens=1024,
        )

        reply = (response.choices[0].message.content or "").strip()

        return {
            "creator": "shofi codex",
            "status": True,
            "question": q,
            "reply": f"I'm shofi's Ai, {reply}",
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
