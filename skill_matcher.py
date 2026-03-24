# skill_matcher.py

def extract_skills(resume_text, required_skills):
    found_skills = []

    for skill in required_skills:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills