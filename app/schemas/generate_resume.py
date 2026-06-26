from pydantic import BaseModel


class GenerateResumeRequest(BaseModel):
    analysis_id: int
    