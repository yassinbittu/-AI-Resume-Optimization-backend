import json

from app.services.ai_provider import generate_response


def detect_industry(resume_json):

    prompt = f"""
You are an Industry Detection AI.

Analyze the resume and identify:

1. Main Industry
2. Sub Industry

Return ONLY valid JSON.

Example:

{{
    "industry": "Software Engineering",
    "sub_industry": "Full Stack Developer"
}}

Resume:

{resume_json}
"""

    response = generate_response(prompt)

    text = response.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)