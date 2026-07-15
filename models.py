from pydantic import BaseModel

class ResumeProfile(BaseModel):
    name: str
    skills: list[str]
    experience_years: int
    current_role: str = "Fresher"

class JobDescription(BaseModel):
    title: str
    required_skills: list[str]
    preferred_skills: list[str] = []
    company: str