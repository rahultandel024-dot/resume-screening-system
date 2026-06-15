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

def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills