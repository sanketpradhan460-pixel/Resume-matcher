
import re
from config import REQUIRED_SKILLS, SKILL_ALIASES


def match_skills(resume_text, required_skills=None):

    resume_text = resume_text.lower()

    if required_skills is None:
        required_skills = REQUIRED_SKILLS

    matched_skills = []
    missing_skills = []

    for skill in required_skills:

        aliases = SKILL_ALIASES.get(skill, [skill])

        found = False

        for alias in aliases:

            pattern = (
                r"(?<![a-zA-Z0-9_])"
                + re.escape(alias.lower())
                + r"(?![a-zA-Z0-9_])"
            )

            if re.search(pattern, resume_text):
                found = True
                break

        if found:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return matched_skills, missing_skills
