from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import json

from app.database import get_db
from app.schemas.generate_resume import GenerateResumeRequest
from app.auth.dependencies import get_current_user
from app.models.analysis_session import AnalysisSession

from app.services.generate_resume import generate_resume_pdf
from app.services.resume_template import build_resume_data

router = APIRouter(
    prefix="/analysis",
    tags=["Generate Resume"],
)


@router.post("/generate-resume")
def generate_resume(
    data: GenerateResumeRequest,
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

    if not analysis.optimized_resume_json:
        return {
            "success": False,
            "message": "Please optimize resume first."
        }

    optimized_resume = json.loads(
        analysis.optimized_resume_json
    )

    industry = analysis.industry
    sub_industry = analysis.sub_industry

    final_resume = build_resume_data(
        resume_json,
        optimized_resume,
        industry,
        sub_industry,
    )

    pdf_path = generate_resume_pdf(
        final_resume
    )

    return {
        "success": True,
        "user_id": current_user.id,
        "analysis_id": data.analysis_id,
        "pdf_path": pdf_path,
        "message": "Resume generated successfully."
    }