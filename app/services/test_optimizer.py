from app.services.resume_optimizer import optimize_resume_content

resume_json = {
    "summary": "Python Developer",
    "skills": ["Python", "FastAPI"]
}

jd_json = {
    "required_skills": [
        "Python",
        "FastAPI",
        "REST API",
        "RAG"
    ]
}

accepted_skills = [
    "REST API",
    "RAG"
]

response = optimize_resume_content(
    resume_json,
    jd_json,
    accepted_skills,
)

print(response)