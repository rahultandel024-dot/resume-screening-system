def calculate_match_score(resume_skills, job_skills):

    matched = 0

    for skill in job_skills:
        if skill in resume_skills:
            matched += 1

    if len(job_skills) == 0:
        return 0

    return round((matched / len(job_skills)) * 100, 2)