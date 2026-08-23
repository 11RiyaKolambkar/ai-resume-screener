SKILLS_DB = [
    "python", "java", "html", "css", "javascript",
    "flask", "django", "sql", "mysql", "postgresql",
    "machine learning", "data science", "react"
]

def extract_skills(text):
    found_skills = []
    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)
    return found_skills


def rank_resumes(job_desc, resumes, resume_names):
    job_desc = job_desc.lower()
    job_skills = extract_skills(job_desc)

    results = []

    for i, resume_text in enumerate(resumes):
        resume_skills = extract_skills(resume_text)

        if len(job_skills) == 0:
            match_percent = 0
        else:
            matched = set(job_skills).intersection(set(resume_skills))
            match_percent = int((len(matched) / len(job_skills)) * 100)

        results.append({
            "name": resume_names[i],
            "score": match_percent,
            "match": match_percent,
            "skills": resume_skills
        })

    return results
