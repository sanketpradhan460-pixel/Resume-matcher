
from sample_data.extractor import extract_text
from matcher import match_skills
from scoring import calculate_score

# Step 1: Extract resume text
file_path = "Resumes/resume.txt"

resume_text = extract_text(file_path)

# Step 2: Match required skills
matched, missing = match_skills(resume_text)

# Step 3: Calculate score
total_required = len(matched) + len(missing)

score = calculate_score(matched, total_required)

# Step 4: Display results
print("\nRESUME SKILL ANALYSIS")
print("=" * 40)

print("\nMatched Skills:")

for skill in matched:
    print("[+]", skill)

print("\nMissing Skills:")

for skill in missing:
    print("[-]", skill)

print("\nSUMMARY")
print("=" * 40)

print("Total Required Skills:", total_required)
print("Matched Skills:", len(matched))
print("Missing Skills:", len(missing))
print("Resume Match Score:", score, "%")
