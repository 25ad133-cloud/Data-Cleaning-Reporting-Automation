"""
Data Cleaning & Reporting Automation
Run: python src/clean_and_report.py
Input: data/employees_raw.csv
Outputs: data/employees_cleaned.csv, reports/summary_report.txt,
         reports/department_summary.csv, reports/salary_by_department.png
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "employees_raw.csv"
CLEAN = ROOT / "data" / "employees_cleaned.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(INPUT)
    original_rows = len(df)

    # Normalize column names and text values.
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    for col in ["name", "department", "email"]:
        df[col] = df[col].astype("string").str.strip()

    # Standardize department labels and email casing.
    df["department"] = df["department"].str.title()
    df["email"] = df["email"].str.lower()

    # Convert invalid/missing values into proper nulls.
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["join_date"] = pd.to_datetime(df["join_date"], errors="coerce", dayfirst=True)

    # Remove duplicate employee records, keeping the first occurrence.
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["employee_id"], keep="first")
    duplicates_removed = before_dedup - len(df)

    # Fill missing department labels and salary with transparent defaults.
    missing_salary = int(df["salary"].isna().sum())
    missing_department = int(df["department"].isna().sum())
    df["department"] = df["department"].fillna("Unknown")
    df["salary"] = df["salary"].fillna(df["salary"].median())

    # Validate email format; flag invalid addresses rather than deleting records.
    df["email_valid"] = df["email"].str.match(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", na=False
    )

    df.to_csv(CLEAN, index=False, date_format="%Y-%m-%d")

    summary = (
        df.groupby("department", dropna=False)
          .agg(employee_count=("employee_id", "count"),
               average_salary=("salary", "mean"),
               total_salary=("salary", "sum"))
          .reset_index()
          .sort_values("department")
    )
    summary.to_csv(REPORTS / "department_summary.csv", index=False)

    # Save a visual summary.
    ax = summary.plot(
        x="department", y="average_salary", kind="bar",
        legend=False, title="Average Salary by Department",
        ylabel="Average salary", xlabel="Department", rot=0
    )
    ax.figure.tight_layout()
    ax.figure.savefig(REPORTS / "salary_by_department.png", dpi=150)
    plt.close(ax.figure)

    report = f"""DATA CLEANING & REPORTING AUTOMATION
=====================================
Input file: {INPUT.relative_to(ROOT)}
Original rows: {original_rows}
Rows after duplicate removal: {len(df)}
Duplicate records removed: {duplicates_removed}
Missing/invalid salaries handled: {missing_salary}
Missing departments filled as 'Unknown': {missing_department}
Invalid email addresses flagged: {int((~df['email_valid']).sum())}

CLEANING ACTIONS
----------------
- Trimmed whitespace from column names and text fields.
- Standardized department names and email casing.
- Converted salary values to numeric; invalid values became missing.
- Parsed join dates into a consistent date format.
- Removed duplicate employee IDs (kept first occurrence).
- Filled missing salaries using the median salary.
- Filled missing departments with 'Unknown'.
- Added an email_valid validation column.

REPORTS CREATED
---------------
- data/employees_cleaned.csv
- reports/department_summary.csv
- reports/salary_by_department.png
"""
    (REPORTS / "summary_report.txt").write_text(report, encoding="utf-8")
    print(report)
    print("Completed successfully.")

if __name__ == "__main__":
    main()
