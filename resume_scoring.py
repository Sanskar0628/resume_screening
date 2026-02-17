def score_resume(resume_skills, job_skills):

    matched_skills = set(resume_skills) & set(job_skills)

    score = len(matched_skills) / len(job_skills) * 100

    return score, list(matched_skills)
