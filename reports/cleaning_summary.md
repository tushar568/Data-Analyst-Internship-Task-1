# Data Cleaning Summary

## Dataset
- **Source file:** `marketing_campaign.csv` (uploaded for this task)
- **Original dimensions:** 2,240 rows × 29 columns
- **Cleaned dimensions:** 2,240 rows × 31 columns
- **Duplicate rows before cleaning:** 0
- **Duplicate rows after cleaning:** 0

## Cleaning performed
1. **Column names:** Converted headers to lowercase `snake_case` for consistent Python use.
2. **Text standardization:** Trimmed whitespace and standardized the casing of `education` and `marital_status` categories. Original category meanings were preserved (including less common values such as `Absurd`, `Alone`, and `YOLO`).
3. **Missing values:** Found 24 missing values in `income`. Filled them with the median income (51,381.50) and added `income_was_missing` (1 = originally missing, 0 = observed) so imputed records remain identifiable.
4. **Date format:** Parsed `dt_customer` using day-first format (`DD-MM-YYYY`) and exported it in ISO format (`YYYY-MM-DD`).
5. **Data types:** Converted numeric columns to numeric types; whole-number fields are stored as nullable integers. `dt_customer` is a date/datetime field during processing.
6. **Duplicates:** Applied exact-row duplicate removal. No duplicate rows were present in the source.
7. **Outlier review:** Used the IQR rule to flag 8 possible income outlier(s) in `income_outlier_flag`. These values were retained rather than automatically deleted because they require domain validation.

## Quality checks
- Missing cells before: 24
- Missing cells after: 0
- Duplicate rows before: 0
- Duplicate rows after: 0
- Rows retained: 2,240 / 2,240

## Notes and assumptions
- The source date examples use day-month-year ordering, so `dt_customer` was parsed with `dayfirst` semantics.
- Median imputation is robust to skew and extreme values. The added audit flag preserves transparency.
- Outliers are flagged, not removed, to avoid discarding potentially valid high-income customers without business context.
- This is a cleaning/preprocessing exercise; no records were removed except exact duplicates (there were none).

## Output
`dataset/cleaned_marketing_campaign.csv`
