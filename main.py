from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = FastAPI()

# Load catalog
df = pd.read_csv("catalog.csv")

# Groq client
api_key = os.getenv("GROQ_API_KEY") or os.getenv("GROK_API_KEY")
client = Groq(api_key=api_key)


# Request schema
class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


# -------------------------
# VAGUE CHECK
# -------------------------
def is_vague(text: str):
    text = text.lower()

    keywords = [
        "developer", "engineer", "job", "role",
        "python", "java", "backend", "frontend",
        "api", "data", "assessment", "hire", "experience"
    ]

    if len(text.split()) >= 5:
        return False

    return not any(k in text for k in keywords)


# -------------------------
# TOP 3 RECOMMENDER (STRICT)
# -------------------------
def recommend(user_text: str):
    user_text = user_text.lower()
    scored = []

    for _, row in df.iterrows():
        score = 0

        name = str(row["name"]).lower()
        desc = str(row["description"]).lower()
        skills = str(row["skills"]).lower().split(";")

        # strong skill match
        for skill in skills:
            skill = skill.strip()
            if skill in user_text:
                score += 10

        # name match
        if any(word in user_text for word in name.split()):
            score += 5

        # description match
        if any(word in user_text for word in desc.split()):
            score += 2

        # 🔥 STRICT FILTER
        if score >= 5:
            scored.append((score, row))

    scored.sort(key=lambda x: x[0], reverse=True)

    # ONLY TOP 3
    results = []
    for _, row in scored[:3]:
        results.append({
            "name": row["name"],
            "url": row["url"],
            "test_type": row["test_type"]
        })

    # fallback
    if len(results) == 0:
        results = df.head(3).to_dict(orient="records")

    return results


# -------------------------
# CHAT ENDPOINT
# -------------------------
@app.post("/chat")
def chat(req: ChatRequest):

    user_text = req.messages[-1].content

    if is_vague(user_text):
        return {
            "reply": "Please provide role, experience level, and key skills.",
            "recommendations": [],
            "end_of_conversation": False
        }

    recs = recommend(user_text)

    prompt = f"""
    You are an SHL hiring assistant.
    Explain why these assessments match:

    {user_text}
    """

    try:
        res = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}]
        )
        reply = res.choices[0].message.content
    except:
        reply = "Here are the most relevant SHL assessments."

    return {
        "reply": reply,
        "recommendations": recs,
        "end_of_conversation": True
    }


@app.get("/health")
def health():
    return {"status": "ok"}