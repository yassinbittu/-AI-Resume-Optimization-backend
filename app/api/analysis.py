from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session

import os
import json
import shutil
from uuid import uuid4

from app.database import get_db

from app.models.analysis_session import AnalysisSession

from app.auth.dependencies import get_current_user

from app.services.text_extractor import extract_text_from_pdf
from app.services.ai_parser import parse_resume
from app.services.jd_parser import parse_job_description
from app.services.comparison_engine import compare_resume_with_jd
from app.services.ats_engine import calculate_ats_score
from app.services.resume_optimizer import optimize_resume_content
from app.services.industry_detector import detect_industry

from app.schemas.optimize import OptimizeRequest

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"],
)

@router.post("/start")
async def start_analysis(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db),
):
    # Create uploads folder
    os.makedirs("uploads/resumes", exist_ok=True)

    # Generate unique filename
    extension = os.path.splitext(resume.filename)[1]
    unique_filename = f"{uuid4()}{extension}"

    file_path = os.path.join(
        "uploads",
        "resumes",
        unique_filename,
    )

    # Save uploaded resume
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    # Extract text
    raw_text = None

    if extension.lower() == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    # Parse Resume
    resume_json = None

    if raw_text:
        try:
            resume_json = parse_resume(raw_text)

        except Exception as e:
            print("Resume Parser Error:", e)

            return {
                "success": False,
                "message": f"Resume parsing failed: {str(e)}"
            }

    # Parse JD
    jd_json = None

    try:
        jd_json = parse_job_description(job_description)

    except Exception as e:
        print("JD Parser Error:", e)

        return {
            "success": False,
            "message": f"JD parsing failed: {str(e)}"
        }

    # Compare
    comparison = compare_resume_with_jd(
        resume_json,
        jd_json,
    )

    industry_data = detect_industry(
    resume_json
)
    print("Industry:", industry_data)

    # ATS Score
    ats_before = calculate_ats_score(
        resume_json,
        jd_json,
    )

    # Save Analysis Session
    analysis = AnalysisSession(
        user_id=None,
        resume_json=json.dumps(resume_json),
        jd_json=json.dumps(jd_json),
        comparison_json=json.dumps(comparison),
        ats_before=ats_before,
        industry=industry_data["industry"],
        sub_industry=industry_data["sub_industry"],
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return {
        "success": True,
        "analysis_id": analysis.id,
        "ats_before": ats_before,
        "industry": industry_data["industry"],
        "sub_industry": industry_data["sub_industry"],
        "comparison": comparison,
        "jd_json":jd_json,
        "resume_json":resume_json,
    }


@router.post("/optimize")
def optimize_resume(
    data: OptimizeRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    analysis = (
        db.query(AnalysisSession)
        .filter(
            AnalysisSession.id == data.analysis_id
        )
        .first()
    )

    if not analysis:
        return {
            "success": False,
            "message": "Analysis session not found."
        }

    resume_json = json.loads(
        analysis.resume_json
    )

    jd_json = json.loads(
        analysis.jd_json
    )

    optimized_resume = optimize_resume_content(
    resume_json,
    jd_json,
    data.accepted_skills,
)
    analysis.optimized_resume_json = json.dumps(
        optimized_resume
)
    db.commit()
    
    print("OPTIMIZED RESUME")
    print(optimized_resume)

    skills = resume_json.get(
        "skills",
        []
    )

    for skill in data.accepted_skills:

        if skill not in skills:
            skills.append(skill)

    resume_json["skills"] = skills

    optimized_data = optimized_resume

    ats_after = calculate_ats_score(
        optimized_data,
        jd_json,
    )

    

    return {
        "success": True,
        "user_id": current_user.id,
        "analysis_id": data.analysis_id,
        "ats_before": analysis.ats_before,
        "ats_after": ats_after,
        "accepted_skills": data.accepted_skills,
        "optimized_skills": resume_json["skills"],
        "optimized_resume": optimized_resume,
    }
