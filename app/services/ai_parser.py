import json

from app.services.ai_provider import generate_response


def parse_resume(raw_text: str):

    prompt = f"""
You are an expert resume parser.

Extract ALL information from the resume.

Return ONLY valid JSON.

{{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",

    "links": [
        {{
            "label": "LinkedIn",
            "url": ""
        }},
        {{
            "label": "GitHub",
            "url": ""
        }},
        {{
            "label": "Portfolio",
            "url": ""
        }},
        {{
            "label": "LeetCode",
            "url": ""
        }}
    ],

    "summary": "",

    "education": [],
    "experience": [],
    "skills": [],
    "projects": [],
    "certifications": []
}}

Rules:

- Extract LinkedIn URLs if present
- Extract GitHub URLs if present
- Extract Portfolio URLs if present
- Extract LeetCode URLs if present
- Extract any other professional links
- If no links exist return []

Resume:

{raw_text}
"""

    response = generate_response(prompt)

    text = response.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "")

    text = text.replace("```", "").strip()

    print("RAW AI RESPONSE")
    print(text)

    data = json.loads(text)

    if "links" not in data:
        data["links"] = []

    return data