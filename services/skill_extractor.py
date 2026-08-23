SKILLS = [
    "python", "java", "sql", "mysql", "flask",
    "django", "machine learning", "nlp",
    "html", "css", "javascript"
]


def extract_skills(text):
    found_skills = []
    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)
    return found_skills
