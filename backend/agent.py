from groq import Groq
import json, os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_milestones(project_description: str, budget: float) -> dict:
    prompt = f"""You are a senior project manager. Analyze this project and return ONLY valid JSON with no extra text, no markdown, no code blocks.

Project: {project_description}
Total Budget: ${budget}

Return this exact JSON structure:
{{
  "project_title": "...",
  "total_duration_days": 30,
  "milestones": [
    {{
      "id": 1,
      "title": "...",
      "description": "...",
      "deliverables": ["item1", "item2"],
      "deadline_days": 7,
      "payment_percentage": 25,
      "evaluation_criteria": ["criterion1", "criterion2"]
    }},
    {{
      "id": 2,
      "title": "...",
      "description": "...",
      "deliverables": ["item1", "item2"],
      "deadline_days": 14,
      "payment_percentage": 25,
      "evaluation_criteria": ["criterion1", "criterion2"]
    }},
    {{
      "id": 3,
      "title": "...",
      "description": "...",
      "deliverables": ["item1", "item2"],
      "deadline_days": 21,
      "payment_percentage": 25,
      "evaluation_criteria": ["criterion1", "criterion2"]
    }},
    {{
      "id": 4,
      "title": "...",
      "description": "...",
      "deliverables": ["item1", "item2"],
      "deadline_days": 30,
      "payment_percentage": 25,
      "evaluation_criteria": ["criterion1", "criterion2"]
    }}
  ]
}}

Rules:
- Create exactly 4 milestones
- payment_percentage must sum to exactly 100
- Be specific and technical
- Return ONLY the JSON, nothing else"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2000,
        temperature=0.3
    )
    raw = response.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())