import os
import json
import shutil
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.resume import Resume
from app.services.text_extractor import extract_text_from_pdf
from app.services.ai_parser import parse_resume

router = APIRouter(
    prefix="/resume",
    tags=["Resume"],
)


@router.get("/")
def resume_home():
    return {
        "success": True,
        "message": "Resume API is working."
    }


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    allowed_extensions = [
        ".pdf",
        ".doc",
        ".docx",
        ".png",
        ".jpg",
        ".jpeg",
    ]

    filename = file.filename.lower()

    if not any(filename.endswith(ext) for ext in allowed_extensions):
        return {
            "success": False,
            "message": "Only PDF, DOC, DOCX, PNG, JPG and JPEG files are allowed."
        }

    # Create uploads folder
    os.makedirs("uploads/resumes", exist_ok=True)

    # Generate unique filename
    extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid4()}{extension}"

    file_path = os.path.join(
        "uploads",
        "resumes",
        unique_filename,
    )

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # -------------------------
    # Extract Raw Text
    # -------------------------

    raw_text = None

    if extension.lower() == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    # -------------------------
    # AI Parse Resume
    # -------------------------

    parsed_json = None

    if raw_text:
        try:
            parsed_json = parse_resume(raw_text)
        except Exception as e:
            print("AI Parser Error:", e)

    # -------------------------
    # Save to Database
    # -------------------------

    resume = Resume(
        user_id=None,  # Guest upload for now
        original_filename=file.filename,
        stored_filename=unique_filename,
        file_path=file_path,
        file_size=os.path.getsize(file_path),
        raw_text=raw_text,
        parsed_json=json.dumps(parsed_json) if parsed_json else None,
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return {
        "success": True,
        "message": "Resume uploaded successfully.",
        "resume_id": resume.id,
        "original_filename": resume.original_filename,
        "stored_filename": resume.stored_filename,
        "file_path": resume.file_path,
        "file_size": resume.file_size,
        "parsed": parsed_json,
    }