"""
Task 1: Data Cleaning and Preprocessing
Run from the project root: python data_cleaning.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "dataset" / "raw_marketing_campaign.csv"
OUTPUT = ROOT / "dataset" / "cleaned_marketing_campaign.csv"

df = pd.read_csv(INPUT, sep=None, engine="python")
print("Original shape:", df.shape)
print("Missing values before:", int(df.isna().sum().sum()))
print("Duplicate rows before:", int(df.duplicated().sum()))

df.columns = (df.columns.str.strip()
              .str.replace(r"([a-z0-9])([A-Z])", r"\1_\2", regex=True)
              .str.replace(r"[^A-Za-z0-9]+", "_", regex=True)
              .str.strip("_").str.lower())

for col in ["education", "marital_status"]:
    df[col] = df[col].astype("string").str.strip()

education_map = {"2n cycle": "2n Cycle", "basic": "Basic",
                 "graduation": "Graduation", "master": "Master", "phd": "PhD"}
marital_map = {"absurd": "Absurd", "alone": "Alone", "divorced": "Divorced",
               "married": "Married", "single": "Single", "together": "Together",
               "widow": "Widow", "yolo": "YOLO"}
df["education"] = df["education"].str.lower().map(education_map).fillna(df["education"])
df["marital_status"] = df["marital_status"].str.lower().map(marital_map).fillna(df["marital_status"])

df["dt_customer"] = pd.to_datetime(df["dt_customer"], format="%d-%m-%Y", errors="coerce")

numeric_cols = [c for c in df.columns if c not in ["education", "marital_status", "dt_customer"]]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["income_was_missing"] = df["income"].isna().astype("int8")
median_income = df["income"].median()
df["income"] = df["income"].fillna(median_income)

df = df.drop_duplicates().copy()

q1, q3 = df["income"].quantile([0.25, 0.75])
iqr = q3 - q1
df["income_outlier_flag"] = ((df["income"] < q1 - 1.5 * iqr) |
                             (df["income"] > q3 + 1.5 * iqr)).astype("int8")

for col in numeric_cols:
    if col != "income":
        df[col] = df[col].round().astype("Int64")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False, date_format="%Y-%m-%d")
print("Cleaned shape:", df.shape)
print("Missing values after:", int(df.isna().sum().sum()))
print("Duplicate rows after:", int(df.duplicated().sum()))
print("Median income used:", round(float(median_income), 2))
print("Potential income outliers flagged:", int(df["income_outlier_flag"].sum()))
print("Saved:", OUTPUT)
