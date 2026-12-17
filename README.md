# 📄 Resume Keyword Matcher

**An automated resume screening and candidate ranking application built using Python and Streamlit.**

Resume Keyword Matcher helps simplify the initial recruitment screening process by extracting information from resumes, identifying relevant technical skills, calculating keyword match percentages, and ranking candidates according to predefined job requirements.

---

## 🚀 Project Overview

Recruiters often receive multiple resumes for a single job opening. Manually reviewing every resume and comparing technical skills can be time-consuming.

The Resume Keyword Matcher automates this initial screening process.

Users can upload multiple PDF or TXT resumes, define required skills, and analyze candidates based on keyword matching.

The application identifies:
- Skills present in each resume.
- Missing required skills.
- Resume keyword match percentage.
- Candidate rankings.
- Downloadable candidate analysis reports.

**Note:** The match percentage represents required-skill keyword coverage. It is not a measure of overall candidate quality or a guarantee of job suitability.

---

## ✨ Features

- **PDF and TXT Support:** Extract readable text from PDF and TXT resumes.
- **Skill Matching:** Identify technical skills using configurable keywords.
- **Skill Aliases:** Recognize alternative names for supported skills.
- **Missing Skill Detection:** Identify skills absent from a candidate's resume.
- **Match Score Calculation:** Calculate percentage-based keyword coverage.
- **Candidate Ranking:** Rank multiple candidates according to their match scores.
- **Custom Job Requirements:** Allow recruiters to define their own required skills.
- **CSV Export:** Generate downloadable candidate analysis reports.
- **Interactive Dashboard:** Analyze resumes through a Streamlit web interface.
- **Error Handling:** Handle unsupported, empty, or unreadable resume files.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| PyMuPDF | PDF text extraction |
| Pandas | Data manipulation and CSV reporting |
| Regular Expressions | Keyword and skill matching |
| pathlib | File and directory handling |

---

## 📁 Project Structure

```text
Resume-matcher/
│
├── Resumes/
│   ├── resume.txt
│   ├── resume2.txt
│   └── resume3.txt
│
├── output/
│   └── candidate_report.csv
│
├── sample_data/
│   └── extractor.py
│
├── config.py
├── matcher.py
├── scoring.py
├── ranker.py
├── report.py
├── app.py
│
├── test_extractor.py
├── test_matcher.py
├── test_ranking.py
├── test_report.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Resume-matcher
```

### 2. Create a Conda environment

```bash
conda create -n resume_matcher python=3.11 -y
```

### 3. Activate the environment

```bash
conda activate resume_matcher
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

### How to use

1. Open the Resume Keyword Matcher application.
2. Enter the required job skills in the sidebar.
3. Upload one or multiple PDF/TXT resumes.
4. Click **Analyze Resumes**.
5. View candidate rankings and match percentages.
6. Expand individual candidates to inspect matched and missing skills.
7. Download the candidate analysis report as a CSV file.

---

## 🧠 How It Works

### 1. Resume Text Extraction

The application extracts readable text from uploaded PDF and TXT files using PyMuPDF and Python file handling.

### 2. Skill Configuration

Required technical skills are maintained in a configurable list. Alternative names for selected skills are defined using a skill alias dictionary.

### 3. Keyword Matching

The application uses Python regular expressions to identify required skills in the extracted resume text.

### 4. Match Score Calculation

The match score is calculated using:

**Match Score = (Number of Matched Skills / Total Required Skills) × 100**

For example, if a job requires 10 skills and a candidate possesses 7:

```text
Match Score = (7 / 10) × 100
            = 70%
```

### 5. Candidate Ranking

Candidates are sorted in descending order according to their calculated match percentages.

### 6. Report Generation

Pandas converts the candidate analysis into a structured DataFrame and exports it as a downloadable CSV report.

---

## 📊 Example Output

```text
RESUME SKILL ANALYSIS

Candidate: Rahul Sharma

Matched Skills:
[+] Python
[+] Machine Learning
[+] SQL
[+] Pandas
[+] NumPy
[+] Git
[+] FastAPI

Missing Skills:
[-] Deep Learning
[-] Scikit-learn
[-] C++

Total Required Skills: 10
Matched Skills: 7
Missing Skills: 3

Resume Match Score: 70%
```

*Illustrative output; actual results depend on the uploaded resume and configured skills.*

---

## 📈 Candidate Ranking

The application compares multiple candidates and ranks them based on their keyword match scores.

| Rank | Candidate | Match Score |
|---:|---|---:|
| 1 | Candidate A | 90% |
| 2 | Candidate B | 80% |
| 3 | Candidate C | 70% |

*Illustrative ranking.*

---

## 📥 CSV Report

The application generates a CSV report containing:

- Candidate rank
- Candidate name
- Match score
- Matched skills
- Missing skills

The report can be downloaded and opened using Microsoft Excel or other spreadsheet applications.

---

## 🔮 Future Improvements

- Semantic skill matching using NLP and sentence embeddings.
- OCR support for scanned PDF resumes.
- Experience and education-based analysis.
- Job description parsing and automatic skill extraction.
- Improved synonym detection and contextual matching.
- Candidate filtering and advanced analytics.
- Cloud deployment and persistent report storage.

---

## ⚠️ Limitations

- The current system uses rule-based keyword matching.
- It may not recognize skills expressed using unsupported synonyms or different wording.
- PDF text extraction may not work for image-only scanned documents without OCR.
- Match percentages measure keyword coverage rather than overall candidate suitability.
- Candidate ranking should be treated as an initial screening aid, not an automated hiring decision.

---

## 👨‍💻 Author

**Sanket Pradhan**

CSE Student | Python Developer | Aspiring AI/ML Engineer

Interested in Python, Machine Learning, Deep Learning, and Backend Development.

---

## 📜 License

This project is intended for educational and internship purposes. Add an appropriate open-source license if you plan to distribute it publicly.