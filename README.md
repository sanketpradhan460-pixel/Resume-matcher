# Resume Keyword Matcher

A Python-based Resume Keyword Matcher that analyzes resumes against predefined job requirements, identifies matched and missing skills, and helps recruiters evaluate candidate suitability.

## Project Overview

The Resume Keyword Matcher is designed to simplify the initial resume screening process. It extracts text from PDF and TXT resumes and compares the extracted content against a configurable list of required technical skills.

The project currently uses rule-based keyword matching to identify relevant skills.

## Features

- Extract text from PDF resumes.
- Read TXT resume files.
- Identify matched technical skills.
- Identify missing required skills.
- Support alternative skill names through aliases.
- Configurable required skill list.
- Case-insensitive skill matching.
- Modular Python architecture.

## Tech Stack

- **Programming Language:** Python
- **PDF Processing:** PyMuPDF
- **Text Matching:** Python Regular Expressions
- **Data Handling:** Pandas (planned)
- **User Interface:** Streamlit (planned)

## Project Structure

```text
Resume-matcher/
│
├── Resumes/
│   └── resume.txt
│
├── output/
│
├── sample_data/
│   └── extractor.py
│
├── config.py
├── matcher.py
├── scoring.py
├── report.py
├── app.py
│
├── test_extractor.py
├── test_matcher.py
│
├── requirements.txt
└── README.md
```

## How It Works

1. **Resume Input:** Provide a resume in PDF or TXT format.
2. **Text Extraction:** Extract readable text using PyMuPDF or Python file handling.
3. **Skill Configuration:** Load required skills and their alternative names.
4. **Skill Matching:** Compare resume content against the required skills.
5. **Result Generation:** Display matched and missing skills.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Resume-matcher
```

Create and activate a Conda environment:

```bash
conda create -n resume_matcher python=3.11 -y
conda activate resume_matcher
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Test resume text extraction:

```bash
python test_extractor.py
```

Test skill matching:

```bash
python test_matcher.py
```

## Example Output

```text
RESUME SKILL ANALYSIS
========================================

Matched Skills:
[+] Python
[+] Machine Learning
[+] SQL
[+] Pandas
[+] NumPy

Missing Skills:
[-] Deep Learning
[-] FastAPI
[-] Git

Total Required Skills: 10
Matched Skills: 7
Missing Skills: 3
```

*Example output is illustrative; actual results depend on the resume and configured skills.*

## Future Improvements

- Calculate resume match percentage.
- Rank multiple candidates based on their scores.
- Support batch processing of multiple resumes.
- Export candidate analysis to CSV.
- Develop an interactive Streamlit dashboard.
- Improve matching accuracy and reduce false positives.

## Current Development Status

The project is under active development.

- [x] PDF and TXT text extraction
- [x] Configurable skill requirements
- [x] Skill matching logic
- [ ] Resume match scoring
- [ ] Candidate ranking
- [ ] CSV report generation
- [ ] Streamlit dashboard

## Author

**Sanket Pradhan**

CSE Student | Python Developer | Aspiring AI/ML Engineer

