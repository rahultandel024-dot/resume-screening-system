from fastapi import APIRouter
from app.models.job_description import JobDescription

router = APIRouter()

SKILLS = [
    "Python",
    "FastAPI",
    "Flask",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "Docker",
    "Git",
    "GitHub",
    "Linux",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "OpenCV"
]

@router.post("/match-job")
def match_job(job: JobDescription):

    job_skills = []

    for skill in SKILLS:
        if skill.lower() in job.description.lower():
            job_skills.append(skill)

    total_skills = len(SKILLS)

    match_score = (len(job_skills) / total_skills) * 100

    return {
        "skills_found_in_job": job_skills,
        "match_score": round(match_score, 2)
    }
@router.get("/skills")
def get_skills():
    return {
        "skills": [
            "Python",
            "FastAPI",
            "Flask",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "Docker",
            "Git",
            "GitHub",
            "Linux"
        ]
    }