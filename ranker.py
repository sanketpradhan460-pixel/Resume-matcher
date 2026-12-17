
from pathlib import Path

from sample_data.extractor import extract_text
from matcher import match_skills
from scoring import calculate_score
from config import REQUIRED_SKILLS


def analyze_resume(file_path):

    # Extract resume text
    resume_text = extract_text(file_path)

    # Match skills
    matched, missing = match_skills(resume_text)

    # Calculate score
    total_skills = len(REQUIRED_SKILLS)

    score = calculate_score(matched, total_skills)

    # Store candidate information
    candidate = {
        "name": Path(file_path).stem,
        "score": score,
        "matched_skills": matched,
        "missing_skills": missing
    }

    return candidate


def rank_candidates(resume_paths):

    candidates = []

    # Analyze every resume
    for file_path in resume_paths:

        candidate = analyze_resume(file_path)

        candidates.append(candidate)

    # Sort candidates by score (highest first)
    candidates.sort(
        key=lambda candidate: candidate["score"],
        reverse=True
    )

    return candidates
