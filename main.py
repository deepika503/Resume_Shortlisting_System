import os
import pandas as pd
from resume_parser import parse_resumes
from skill_matcher import extract_skills
from scoring import calculate_score

REQUIRED_SKILLS = [
    "python",
    "machine learning",
    "data analysis",
    "sql",
    "communication"
]


def main():
    print("Resume Shortlisting System Started...\n")

    base_path = os.path.dirname(os.path.abspath(__file__))
    resume_folder = os.path.join(base_path, "resumes")

    resumes = parse_resumes(resume_folder)

    results = []

    for resume in resumes:
        matched_skills = extract_skills(resume["text"], REQUIRED_SKILLS)
        score = calculate_score(matched_skills, REQUIRED_SKILLS)

        results.append({
            "Candidate Name": resume["file_name"],
            "Matched Skills": ", ".join(matched_skills),
            "Score (%)": score
        })

    #  Sort
    results = sorted(results, key=lambda x: x["Score (%)"], reverse=True)

    #  Add ranking
    for i, r in enumerate(results, start=1):
        r["Rank"] = i

    #  Convert to DataFrame
    df = pd.DataFrame(results)

    #  Create output folder
    output_folder = os.path.join(base_path, "output")
    os.makedirs(output_folder, exist_ok=True)

    #  Save CSV
    csv_path = os.path.join(output_folder, "shortlist.csv")
    df.to_csv(csv_path, index=False)

    #  Save Excel
    excel_path = os.path.join(output_folder, "shortlist.xlsx")
    df.to_excel(excel_path, index=False)

    print(" Shortlist generated successfully!")
    print("CSV:", csv_path)
    print("Excel:", excel_path)


if __name__ == "__main__":
    main()