IMPORTANT_SKILLS = [
    "Python", "SQL", "Tableau", "Power BI", "Excel",
    "dashboard", "dashboarding", "forecasting",
    "machine learning", "stakeholder", "cross-functional"
]

def check_hallucinated_skills(resume_text, output_text):
    warnings = []

    resume_lower = resume_text.lower()
    output_lower = output_text.lower()

    for skill in IMPORTANT_SKILLS:
        if skill.lower() in output_lower and skill.lower() not in resume_lower:
            warnings.append(skill)

    return warnings