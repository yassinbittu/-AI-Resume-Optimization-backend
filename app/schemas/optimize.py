from pydantic import BaseModel


class OptimizeRequest(BaseModel):
    analysis_id: int

    accepted_skills: list[str] = []

    rejected_skills: list[str] = []