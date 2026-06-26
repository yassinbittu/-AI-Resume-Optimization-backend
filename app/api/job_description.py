from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json

from app.database import get_db
from app.models.job_description import JobDescription
from app.schemas.job_description import JDInput
from app.services.jd_parser import parse_job_description

router = APIRouter(
    prefix="/jd",
    tags=["Job Description"],
)


@router.get("/")
def jd_home():
    return {
        "success": True,
        "message": "Job Description API is working."
    }

@router.get("/test-ai")
def test_ai():

    jd = """
    Looking for Python Developer

    Qualification:
    B.Tech in Computer Science

    Experience:
    0-2 years

    Required Skills:
    Python
    FastAPI
    SQL
    PostgreSQL
    REST API

    Preferred:
    LLM
    Prompt Engineering
    RAG
    Vector Database

    Certifications:
    AWS

    Responsibilities:
    Build APIs
    Develop AI applications
    """

    return parse_job_description(jd)

@router.post("/upload")
def upload_job_description(
    data: JDInput,
    db: Session = Depends(get_db),
):
    parsed_json = parse_job_description(
        data.job_description
    )

    jd = JobDescription(
        user_id=None,  # JWT later
        title=parsed_json.get("job_title"),
        company=None,
        jd_text=data.job_description,
        parsed_json=json.dumps(parsed_json),
    )

    db.add(jd)
    db.commit()
    db.refresh(jd)

    return {
        "success": True,
        "jd_id": jd.id,
        "parsed": parsed_json,
    }