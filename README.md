# Data Cleaning & Reporting Automation

A beginner-friendly Python project that cleans a messy employee dataset and automatically generates summary reports and a chart.

## Features
- Removes duplicate employee IDs.
- Trims whitespace and standardizes text values.
- Converts invalid salary values to missing values.
- Parses dates into a consistent format.
- Fills missing salaries with the median and missing departments with `Unknown`.
- Validates email addresses without deleting records.
- Exports a cleaned CSV, department summary, text report, and chart.

## Project structure
```text
data-cleaning-reporting-automation/
├── data/
│   └── employees_raw.csv
├── reports/
├── src/
│   └── clean_and_report.py
├── requirements.txt
└── README.md
```

## Run the project
1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python src/clean_and_report.py
   ```

Generated files will appear in `data/` and `reports/`.

## Tools used
- Python
- pandas
- Matplotlib
- CSV

## GitHub submission
Create a new GitHub repository, extract this ZIP file, and upload the project files (or push the extracted folder using Git). Include the generated report files after running the script if your submission requires output evidence.

## Notes
This project uses fictional sample employee data. Median salary is used to fill missing salary values; in a real business workflow, confirm the appropriate rule with the data owner before applying it.
