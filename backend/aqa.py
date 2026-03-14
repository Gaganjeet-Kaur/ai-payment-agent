from groq import Groq
import json, os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def evaluate_submission(milestone: dict, submitted_work: str, work_type: str) -> dict:
    prompt = f"""You are a strict quality evaluator. Evaluate the submitted work against milestone criteria.
Return ONLY valid JSON, no markdown, no code blocks, no extra text.

MILESTONE TITLE: {milestone["title"]}
EVALUATION CRITERIA: {json.dumps(milestone["evaluation_criteria"])}
EXPECTED DELIVERABLES: {json.dumps(milestone["deliverables"])}
WORK TYPE: {work_type}

SUBMITTED WORK:
{submitted_work}

Return this exact JSON:
{{
  "status": "FULLY_COMPLETED",
  "score": 85,
  "completion_percentage": 85,
  "feedback": "specific feedback here",
  "missing_items": [],
  "payment_recommendation": 85
}}

status must be exactly one of: FULLY_COMPLETED, PARTIALLY_COMPLETED, UNMET
score and payment_recommendation must be 0-100 integers
Return ONLY the JSON, nothing else"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=800,
        temperature=0.1
    )
    raw = response.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())