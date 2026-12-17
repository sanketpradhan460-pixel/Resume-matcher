
from pathlib import Path

from ranker import rank_candidates
from report import generate_csv_report


# Find all resumes
resume_folder = Path("Resumes")

resume_paths = list(resume_folder.glob("*.txt"))
resume_paths += list(resume_folder.glob("*.pdf"))


# Rank candidates
ranked_candidates = rank_candidates(resume_paths)


# Generate CSV report
generate_csv_report(ranked_candidates)


# Display confirmation
print("\nCSV report generation completed!")
