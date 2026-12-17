from pathlib import Path
from ranker import rank_candidates


# Get all TXT and PDF resumes
resume_folder = Path("Resumes")

resume_paths = list(resume_folder.glob("*.txt"))
resume_paths += list(resume_folder.glob("*.pdf"))


# Rank candidates
ranked_candidates = rank_candidates(resume_paths)


# Display results
print("\nCANDIDATE RANKING")
print("=" * 60)

for rank, candidate in enumerate(ranked_candidates, start=1):

    print(f"\nRank: {rank}")
    print("Candidate:", candidate["name"])
    print("Match Score:", candidate["score"], "%")
    print("Matched Skills:", candidate["matched_skills"])
    print("Missing Skills:", candidate["missing_skills"])

print("\nTotal Candidates:", len(ranked_candidates))