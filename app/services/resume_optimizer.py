from app.services.ai_provider import generate_response
import json


def optimize_resume_content(
    resume_json,
    jd_json,
    accepted_skills,
):

    prompt = f"""
You are an ATS Resume Optimizer.

Resume:
{resume_json}

Job Description:
{jd_json}

Accepted Skills:
{accepted_skills}

Improve:
1. Summary
2. Skills
3. Projects

Return ONLY valid JSON.
"""

    response = generate_response(prompt)

    text = response.strip()
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)