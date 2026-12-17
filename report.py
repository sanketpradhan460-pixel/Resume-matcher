
import pandas as pd
from pathlib import Path


def generate_csv_report(candidates, output_path="output/candidate_report.csv"):

    # Create output directory if it doesn't exist
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Prepare data for CSV
    report_data = []

    for rank, candidate in enumerate(candidates, start=1):

        report_data.append({
            "Rank": rank,
            "Candidate": candidate["name"],
            "Match Score": candidate["score"],
            "Matched Skills": ", ".join(candidate["matched_skills"]),
            "Missing Skills": ", ".join(candidate["missing_skills"])
        })

    # Convert data into DataFrame
    df = pd.DataFrame(report_data)

    # Export DataFrame to CSV
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Report successfully generated: {output_path}")

    return output_path
