from sample_data.extractor import extract_text

file_path = "Resumes/resume.txt"

text = extract_text(file_path)

print("Extracted Resume Content:")
print("-" * 40)

print(text)

print("-" * 40)

print("Extraction successful:", bool(text.strip()))