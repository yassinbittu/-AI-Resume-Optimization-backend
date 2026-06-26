import json

from app.services.ai_provider import generate_response


def parse_job_description(jd_text: str):

    prompt = f"""
You are an expert Job Description parser.

Extract the following information.

Return ONLY valid JSON.

{{
    "job_title": "",
    "education": [],
    "experience": "",
    "required_skills": [],
    "preferred_skills": [],
    "projects": [],
    "certifications": [],
    "keywords": [],
    "responsibilities": []
}}

Job Description:

{jd_text}
"""

    response = generate_response(prompt)

    text = response.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)