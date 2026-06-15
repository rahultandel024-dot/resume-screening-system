from pydantic import BaseModel

class ResumeData(BaseModel):
    filename: str
    skills: list[str]
    match_score: float = 0.0