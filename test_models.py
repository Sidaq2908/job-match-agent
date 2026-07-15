from models import ResumeProfile, JobDescription

# Valid resume
resume = ResumeProfile(
    name="Sidaq",
    skills=["Python", "Django", "MySQL", "HTML", "CSS"],
    experience_years=1
)
print(resume)
print(resume.model_dump())

# Valid job
job = JobDescription(
    title="Python Developer",
    required_skills=["Python", "FastAPI", "SQL"],
    preferred_skills=["Docker", "AWS"],
    company="TechStartup"
)
print(job)

# Pydantic catching bad data
try:
    bad = ResumeProfile(name="Sidaq", skills="Python", experience_years="one")
except Exception as e:
    print("\nValidation error caught (this is expected):", e)