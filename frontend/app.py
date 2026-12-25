
import streamlit as st
import pandas as pd
from pathlib import Path
import tempfile

from sample_data.extractor import extract_text
from matcher import match_skills
from scoring import calculate_score
from report import generate_csv_report
from config import REQUIRED_SKILLS


# Page configuration
st.set_page_config(
    page_title="Resume Keyword Matcher",
    page_icon="📄",
    layout="wide"
)


# Application title
st.title("📄 Resume Keyword Matcher")
st.write(
    "Analyze resumes, identify matching skills, "
    "and rank candidates according to job requirements."
)


# Sidebar
st.sidebar.header("Job Requirements")

required_skills_input = st.sidebar.text_area(
    "Enter required skills (comma-separated)",
    value=", ".join(REQUIRED_SKILLS)
)

required_skills = [
    skill.strip()
    for skill in required_skills_input.split(",")
    if skill.strip()
]

# Upload resumes
st.subheader("Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF or TXT resumes",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


if st.button("Analyze Resumes", type="primary"):

    if not uploaded_files:
        st.warning("Please upload at least one resume.")

    elif not required_skills:
        st.warning("Please enter at least one required skill.")

    else:

        candidates = []

        with st.spinner("Analyzing resumes..."):

            for uploaded_file in uploaded_files:

                suffix = Path(uploaded_file.name).suffix.lower()

                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                try:
                    resume_text = extract_text(temp_path)

                    matched, missing = match_skills(
                        resume_text,
                        required_skills
                    )

                    score = calculate_score(
                        matched,
                        len(required_skills)
                    )

                    candidates.append({
                        "name": uploaded_file.name,
                        "score": score,
                        "matched_skills": matched,
                        "missing_skills": missing
                    })

                except Exception as error:
                    st.error(
                        f"Could not process {uploaded_file.name}: {error}"
                    )

                finally:
                    Path(temp_path).unlink(missing_ok=True)

        # Rank candidates
        candidates.sort(
            key=lambda candidate: candidate["score"],
            reverse=True
        )

        if candidates:

            st.success("Resume analysis completed!")

            st.subheader("Candidate Rankings")

            report_data = []

            for rank, candidate in enumerate(candidates, start=1):

                report_data.append({
                    "Rank": rank,
                    "Candidate": candidate["name"],
                    "Match Score (%)": candidate["score"],
                    "Matched Skills": ", ".join(
                        candidate["matched_skills"]
                    ),
                    "Missing Skills": ", ".join(
                        candidate["missing_skills"]
                    )
                })

            df = pd.DataFrame(report_data)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            # Summary metrics
            col1, col2, col3 = st.columns(3)

            col1.metric("Total Candidates", len(candidates))

            col2.metric(
                "Highest Match",
                f"{candidates[0]['score']}%"
            )

            col3.metric(
                "Average Match",
                f"{df['Match Score (%)'].mean():.2f}%"
            )

            # Individual candidate details
            st.subheader("Candidate Skill Analysis")

            for rank, candidate in enumerate(candidates, start=1):

                with st.expander(
                    f"Rank {rank}: {candidate['name']} "
                    f"({candidate['score']}%)"
                ):

                    st.write("**Matched Skills**")
                    st.write(
                        ", ".join(candidate["matched_skills"]) or "None"
                    )

                    st.write("**Missing Skills**")
                    st.write(
                        ", ".join(candidate["missing_skills"]) or "None"
                    )

            # CSV Download
            csv = df.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                label="Download Candidate Report",
                data=csv,
                file_name="candidate_report.csv",
                mime="text/csv"
            )
