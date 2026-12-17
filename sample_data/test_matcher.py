
from sample_data.extractor import extract_text
from matcher import match_skills


file_path = "Resumes/resume.txt"

resume_text = extract_text(file_path)

matched, missing = match_skills(resume_text)


print("\nRESUME SKILL ANALYSIS")
print("=" * 40)
print("\nMatched Skills:")
for skill in matched:
    print("[+]", skill)

print("\nMissing Skills:")

for skill in missing:
    print("[-]", skill)

print("\nTotal Required Skills:", len(matched) + len(missing))
print("Matched Skills:", len(matched))
print("Missing Skills:", len(missing))
