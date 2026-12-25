from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="AI Travel Buddy API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserPrefs(BaseModel):
    origin_country: Optional[str] = "Ghana"
    passport_country: Optional[str] = "Ghana"
    budget_amount: Optional[float] = None
    budget_currency: Optional[str] = "GHS"
    travel_style: Optional[str] = "budget"
    interests: List[str] = []

class ChatRequest(BaseModel):
    session_id: str
    message: str
    user_prefs: Optional[UserPrefs] = None

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/chat")
def chat_mock(req: ChatRequest):
    return {
        "session_id": req.session_id,
        "reply_markdown": f"**Mock reply:** You said *\"{req.message}\"*. Gemini integration comes next on Day 3!",
        "estimated_budget": None,
        "sources": [],
        "follow_up_suggestions": [
            "Compare bus vs. ride-hail from Accra to Cape Coast",
            "What is the weather forecast for Cape Coast?"
        ],
    }