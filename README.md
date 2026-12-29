# Task 1 – Data Cleaning and Preprocessing

A Pandas-based data cleaning project for the Data Analyst Internship.

## Objective
Prepare the raw Customer Personality / Marketing Campaign dataset for analysis by handling missing values, duplicate records, inconsistent text, dates, column names, and data types.

## Project structure
```text
Task-1-Data-Cleaning/
├── dataset/
│   ├── raw_marketing_campaign.csv
│   └── cleaned_marketing_campaign.csv
├── notebook/
│   └── data_cleaning.ipynb
├── reports/
│   └── cleaning_summary.md
├── screenshots/
├── data_cleaning.py
└── README.md
```

## Tools
- Python
- Pandas
- NumPy
- Jupyter Notebook / Google Colab

## How to run
1. Install dependencies: `pip install pandas numpy jupyter`
2. Run `jupyter notebook`.
3. Open `notebook/data_cleaning.ipynb` and run all cells.

Alternatively, run:
```bash
python data_cleaning.py
```
The script expects `dataset/raw_marketing_campaign.csv` and writes `dataset/cleaned_marketing_campaign.csv`.

## Key decisions
- Missing `income` values are imputed using the median.
- `income_was_missing` records which values were imputed.
- Dates are parsed as day-month-year and exported as `YYYY-MM-DD`.
- Exact duplicates are removed.
- Potential income outliers are flagged using IQR and retained for domain review.

See `reports/cleaning_summary.md` for the measured before-and-after results.
