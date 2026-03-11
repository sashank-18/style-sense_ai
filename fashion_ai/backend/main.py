import os
import re
import base64
import json
from typing import Optional, List, Any

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────
# APP INITIALIZATION
# ─────────────────────────────────────────

app = FastAPI(
    title="StyleSense AI API",
    description="Backend for StyleSense AI — Fashion Intelligence Platform",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment variables.")

client = Groq(api_key=GROQ_API_KEY)

# ─────────────────────────────────────────
# PYDANTIC MODELS
# ─────────────────────────────────────────

class TrendRequest(BaseModel):
    query: str
    gender: Optional[str] = "Women"
    season: Optional[str] = "All Seasons"
    budget: Optional[str] = "₹2K–₹5K"


class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Any]] = None


class QuizRequest(BaseModel):
    answers: dict


class WardrobeOutfitRequest(BaseModel):
    items: List[dict]


# ─────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────

def encode_image(file_bytes: bytes, mime_type: str):
    return f"data:{mime_type};base64,{base64.b64encode(file_bytes).decode()}"


def strip_json_fences(raw: str):
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    return raw.strip()


def call_text(system, user, max_tokens=1500, temperature=0.7):

    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        model="llama-3.3-70b-versatile",
        temperature=temperature,
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content


def call_vision(prompt, image_url, max_tokens=2000):
    # meta-llama/llama-4-scout-17b-16e-instruct is Groq's current
    # recommended vision model after llama-3.2-11b-vision-preview was
    # decommissioned on April 14 2025.
    # temperature must NOT be passed — the vision model rejects it.
    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ],
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content


STYLIST_SYSTEM = """
You are StyleSense, an elite AI fashion stylist with 15 years of experience.
You understand color theory, silhouettes, fabrics, runway trends, and Indian retail.

Your responses must:
• Be formatted in Markdown
• Be practical and specific
• Avoid generic fashion advice
"""

# ─────────────────────────────────────────
# ROOT ENDPOINT
# ─────────────────────────────────────────

@app.get("/")
def root():
    return {
        "name": "StyleSense AI API",
        "status": "running",
        "version": "2.0",
        "routes": [
            "/analyze_photo",
            "/trendsense",
            "/tryon",
            "/style_quiz",
            "/wardrobe_outfits",
            "/chat",
        ],
    }


# ─────────────────────────────────────────
# ANALYZE PHOTO
# ─────────────────────────────────────────

@app.post("/analyze_photo")
async def analyze_photo(
    file: UploadFile = File(...),
    focus: Optional[str] = Form("Color Palette,Outfit Recommendations"),
    budget: Optional[str] = Form("₹2K–₹5K"),
    gender: Optional[str] = Form("Women"),
):

    contents = await file.read()

    if not contents:
        raise HTTPException(status_code=400, detail="Empty image uploaded.")

    image_url = encode_image(contents, file.content_type or "image/jpeg")

    prompt = f"""
Analyze this fashion image.

User context:
Gender: {gender}
Budget: {budget}
Focus areas: {focus}

Produce a Markdown **Style Report** including:

1. Color analysis
2. Silhouette analysis
3. 3 outfit recommendations
4. Shopping suggestions
"""

    try:
        result = call_vision(prompt, image_url)
        return {"analysis": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────
# TRENDSENSE
# ─────────────────────────────────────────

@app.post("/trendsense")
async def trendsense(request: TrendRequest):

    user_prompt = f"""
Trend request: {request.query}

Context:
Gender: {request.gender}
Season: {request.season}
Budget: {request.budget}

Generate 3 fashion outfits based on this trend.
Include styling advice.
"""

    try:
        result = call_text(STYLIST_SYSTEM, user_prompt)
        return {"trends": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────
# TRY ON
# ─────────────────────────────────────────

@app.post("/tryon")
async def tryon(
    person_image: UploadFile = File(...),
    outfit_image: UploadFile = File(...),
):

    person = await person_image.read()
    outfit = await outfit_image.read()

    if not person or not outfit:
        raise HTTPException(status_code=400, detail="Both images required.")

    garment_url = encode_image(outfit, outfit_image.content_type)

    prompt = """
Describe this clothing item including:
• color
• style
• fabric
"""

    try:
        garment = call_vision(prompt, garment_url)

    except Exception:
        garment = "Garment detected."

    return {
        "status": "success",
        "garment_analysis": garment,
        "note": "Full virtual try-on requires external diffusion model."
    }


# ─────────────────────────────────────────
# STYLE QUIZ
# ─────────────────────────────────────────

@app.post("/style_quiz")
async def style_quiz(request: QuizRequest):

    answers = "\n".join([f"{k}: {v}" for k, v in request.answers.items()])

    prompt = f"""
Based on these answers:

{answers}

Generate a Style DNA profile including:
• style archetype
• color palette
• capsule wardrobe
"""

    try:
        result = call_text(STYLIST_SYSTEM, prompt)
        return {"quiz_result": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────
# WARDROBE OUTFITS
# ─────────────────────────────────────────

@app.post("/wardrobe_outfits")
async def wardrobe_outfits(request: WardrobeOutfitRequest):

    items = "\n".join([item.get("name", "") for item in request.items])

    prompt = f"""
User wardrobe:

{items}

Create 4 outfits using only these items.
"""

    try:
        result = call_text(STYLIST_SYSTEM, prompt)
        return {"wardrobe_report": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────
# CHAT
# ─────────────────────────────────────────

@app.post("/chat")
async def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message empty.")

    messages = [{"role": "system", "content": STYLIST_SYSTEM}]

    if request.history:
        for msg in request.history[-10:]:
            if isinstance(msg, dict):
                messages.append(
                    {"role": msg.get("role"), "content": msg.get("content")}
                )

    messages.append({"role": "user", "content": request.message})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=800,
        )

        return {"reply": response.choices[0].message.content}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))