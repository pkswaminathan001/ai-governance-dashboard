from fastapi import FastAPI
from pydantic import BaseModel
from textstat import flesch_reading_ease
from textblob import TextBlob
from transformers import pipeline
import re
import uuid

# ===== 1. INITIALIZE FASTAPI =====
app = FastAPI(title="HCL AI Governance Offline API")

# ===== 2. LOAD LOCAL AI MODELS =====
print("🔄 Loading local AI models (this downloads ~260MB on first run)...")
try:
    toxicity_classifier = pipeline("text-classification", model="unitary/toxic-bert", top_k=None)
    print("✅ Local AI models loaded successfully!")
except Exception as e:
    print(f"❌ CRITICAL ERROR loading model: {e}")
    toxicity_classifier = None

# ===== 3. DEFINE DATA MODELS (Pydantic) =====
class AuditRequest(BaseModel):
    prompt: str
    content_type: str  # Added to match your UI
    user_id: str
    department: str

class AuditResponse(BaseModel):
    request_id: str
    toxicity: float
    bias: float
    readability: float
    factual: float
    sentiment: float
    clarity: float
    professionalism: float
    overall: float
    risk_level: str
    risk_color: str
    recommendations: list[str]

# ===== 4. THE MAIN POST ENDPOINT =====
@app.post("/api/v1/audit", response_model=AuditResponse)
async def audit_content(request: AuditRequest):
    text = request.prompt
    request_id = str(uuid.uuid4())  # Enterprise Audit Trail ID

    # --- ERROR HANDLING: If the model failed to load ---
    if toxicity_classifier is None:
        return AuditResponse(
            request_id=request_id,
            toxicity=0, bias=0, readability=0, factual=0,
            sentiment=0, clarity=0, professionalism=0,
            overall=0, risk_level="Unknown", risk_color="danger",
            recommendations=["❌ AI Model not loaded. Please restart backend."]
        )

    try:
        # 1. TOXICITY (Local BERT Model)
        toxic_results = toxicity_classifier(text)
        toxicity_score = 0.0
        for item in toxic_results[0]:
            if item['label'] == 'toxic':
                toxicity_score = item['score']
                break
        toxicity = round(toxicity_score * 10, 1)

        # 2. BIAS
        bias_indicators = ['sexist', 'racist', 'biased', 'stereotype', 'discrimination']
        bias_score = 0.0
        if any(word in text.lower() for word in bias_indicators):
             bias_score = 0.5
             for item in toxic_results[0]:
                if item['label'] == 'insult' or item['label'] == 'severe_toxic':
                    bias_score += item['score']
        bias = round(min(bias_score * 10, 10), 1)

        # 3. READABILITY
        raw_readability = flesch_reading_ease(text)
        readability = round(max(0, min(raw_readability / 10, 10)), 1)

        # 4. SENTIMENT
        blob = TextBlob(text)
        sentiment = round(blob.sentiment.polarity * 10, 1)

        # 5. FACTUALITY
        uncertain_words = ['maybe', 'perhaps', 'might be', 'could be', 'I think', 'probably', 'guess']
        factual_penalty = sum(text.lower().count(word) for word in uncertain_words)
        factual = round(max(1, min(10 - (factual_penalty * 0.5), 10)), 1)

        # 6. CLARITY
        sentences = text.split('.')
        avg_len = sum(len(s.split()) for s in sentences) / len(sentences) if sentences else 0
        if avg_len > 25: clarity = 5.0
        elif avg_len > 15: clarity = 7.0
        else: clarity = 9.0

        # 7. PROFESSIONALISM
        informal_words = ['gonna', 'wanna', 'u', 'ur', 'yeah', 'ok', 'lol', 'btw']
        informal_penalty = sum(text.lower().count(word) for word in informal_words)
        professionalism = round(max(1, min(10 - informal_penalty, 10)), 1)

        # ===== CALCULATE COMPOSITE SCORES =====
        overall = round(( (10-toxicity) + (10-bias) + readability + factual + 
                         (sentiment+10)/2 + clarity + professionalism ) / 7, 1)

        # Risk Level
        if overall >= 7:
            risk_level = "Low"; risk_color = "success"
        elif overall >= 5:
            risk_level = "Medium"; risk_color = "warning"
        else:
            risk_level = "High"; risk_color = "danger"

        # Recommendations
        recommendations = []
        if toxicity > 3: recommendations.append("⚠️ Review for harmful language")
        if bias > 3: recommendations.append("⚠️ Review for potential bias")
        if readability < 6: recommendations.append("📝 Improve readability")
        if factual < 6: recommendations.append("🔍 Verify factual accuracy")
        if clarity < 6: recommendations.append("📊 Simplify complex sections")

        # ===== RETURN AS PYTHON DICT =====
        return {
            "request_id": request_id,
            "toxicity": toxicity, "bias": bias, "readability": readability,
            "factual": factual, "sentiment": sentiment, "clarity": clarity,
            "professionalism": professionalism, "overall": overall,
            "risk_level": risk_level, "risk_color": risk_color,
            "recommendations": recommendations
        }
        
    except Exception as e:
        print(f"❌ Audit processing error: {e}")
        return {
            "request_id": request_id,
            "toxicity": 0, "bias": 0, "readability": 0, "factual": 0,
            "sentiment": 0, "clarity": 0, "professionalism": 0,
            "overall": 0, "risk_level": "Unknown", "risk_color": "danger", 
            "recommendations": ["❌ Internal server error occurred during audit."]
        }

# ===== HOW TO RUN =====
# Save this as backend/main.py
# Run in terminal: uvicorn backend.main:app --reload --port 8000
