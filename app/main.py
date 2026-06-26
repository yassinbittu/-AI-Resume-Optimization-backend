from fastapi import FastAPI

from app.database import Base, engine

# Import models
from app.models.user import User
from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.models.analysis_session import AnalysisSession

# Import Apis
from app.api.resume import router as resume_router
from app.api.job_description import router as jd_router
from app.api.analysis import router as analysis_router
from app.api.generate_resume import router as generate_resume_router

# Import auth
from app.auth.security import hash_password
from app.auth.router import router as auth_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Resume AI Backend",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(resume_router)
app.include_router(jd_router)
app.include_router(analysis_router)
app.include_router(generate_resume_router)

@app.get("/")
def root():
    return {
        "message": "Resume AI Backend is running 🚀"
    }

@app.get("/test-hash")
def test_hash():
    password = "admin123"

    return {
        "password": password,
        "hash": hash_password(password)
    }