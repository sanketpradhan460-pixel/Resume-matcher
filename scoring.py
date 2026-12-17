def calculate_score(matched_skills,total_required_skills):

    if total_required_skills == 0:
        return 0.0

    score=(len(matched_skills)/total_required_skills)*100

    return round(score,2)