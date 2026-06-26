from app.services.industry_detector import detect_industry

resume = {
    "skills": [
        "Python",
        "React.js",
        "FastAPI",
        "PostgreSQL"
    ]
}

result = detect_industry(resume)

print(result)