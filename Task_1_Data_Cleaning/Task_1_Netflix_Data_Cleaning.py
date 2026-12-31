
# ============================================================
# AUSPIFY TECHNOLOGIES INTERNSHIP
# TASK 1: NETFLIX DATA CLEANING & PREPARATION
# ============================================================

import pandas as pd
from pathlib import Path

# ------------------------------------------------------------
# STEP 1: DEFINE FILE PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_DIR / "Dataset" / "Dataset.csv"

OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CLEANED_FILE = OUTPUT_DIR / "Cleaned_Netflix_Dataset.csv"
REPORT_FILE = OUTPUT_DIR / "Data_Cleaning_Report.csv"

print("=" * 65)
print("       AUSPIFY - NETFLIX DATA CLEANING & PREPARATION")
print("=" * 65)

# ------------------------------------------------------------
# STEP 2: IMPORT DATASET USING PANDAS
# ------------------------------------------------------------

print("\nSTEP 1: IMPORTING DATASET")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found at: {INPUT_FILE}\n"
        "Please place Dataset.csv inside the Dataset folder."
    )

df = pd.read_csv(INPUT_FILE)

print("\nDataset imported successfully!")

print("\nOriginal Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# Check required columns
required_columns = [
    "show_id", "type", "title", "director",
    "country", "date_added", "release_year",
    "rating", "duration", "listed_in"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

# ------------------------------------------------------------
# STEP 3: IDENTIFY MISSING VALUES
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 2: IDENTIFYING MISSING VALUES")
print("=" * 65)

# Convert empty or whitespace-only cells into missing values
text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].replace(r"^\s*$", pd.NA, regex=True)

missing_before = df.isna().sum()

print("\nMissing Values Before Cleaning:")
print(missing_before)

print("\nTotal Missing Values:", int(missing_before.sum()))

# ------------------------------------------------------------
# STEP 4: HANDLE MISSING VALUES
# ------------------------------------------------------------

print("\nHandling Missing Values...")

# Essential identification fields:
# Records without an ID or title cannot be reliably identified.
df = df.dropna(subset=["show_id", "title"])

# Fill missing categorical information with meaningful labels.
fill_values = {
    "director": "Unknown",
    "country": "Unknown",
    "rating": "Not Rated",
    "duration": "Unknown",
    "listed_in": "Unknown"
}

for col, replacement in fill_values.items():
    df[col] = df[col].fillna(replacement)

print("Missing-value handling completed.")

# ------------------------------------------------------------
# STEP 5: REMOVE DUPLICATE RECORDS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 3: REMOVING DUPLICATE RECORDS")
print("=" * 65)

duplicates_before = int(df.duplicated().sum())

print("\nDuplicate Rows Found:", duplicates_before)

df = df.drop_duplicates()

# Each show should have a unique show_id.
duplicate_ids = int(df["show_id"].duplicated().sum())

print("Duplicate Show IDs Found:", duplicate_ids)

df = df.drop_duplicates(subset=["show_id"], keep="first")

print("\nDuplicate removal completed.")

# ------------------------------------------------------------
# STEP 6: STANDARDIZE DATA FORMATTING
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 4: STANDARDIZING DATA")
print("=" * 65)

# Remove unnecessary spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Standardize Type
df["type"] = df["type"].str.lower().map({
    "movie": "Movie",
    "tv show": "TV Show"
}).fillna("Unknown")

# Standardize Rating
df["rating"] = df["rating"].str.upper()

# Standardize Country formatting
def clean_country(value):
    if value == "Unknown":
        return value

    countries = [
        country.strip()
        for country in value.split(",")
        if country.strip()
    ]

    return ", ".join(countries)

df["country"] = df["country"].apply(clean_country)

# Standardize Director names and listed genres
df["director"] = df["director"].str.replace(
    r"\s+", " ", regex=True
)

df["listed_in"] = df["listed_in"].str.replace(
    r"\s+", " ", regex=True
)

# Convert release_year into numeric format
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
).astype("Int64")

# Convert date_added into proper date format
df["date_added"] = pd.to_datetime(
    df["date_added"], errors="coerce"
)

print("\nFormatting standardization completed.")

print("\nStandardized Type Values:")
print(df["type"].value_counts(dropna=False))

print("\nStandardized Rating Values:")
print(df["rating"].value_counts().head(10))

# ------------------------------------------------------------
# STEP 7: FINAL DATA QUALITY CHECK
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("FINAL DATA QUALITY CHECK")
print("=" * 65)

missing_after = df.isna().sum()

print("\nMissing Values After Cleaning:")
print(missing_after)

print("\nTotal Missing Values After Cleaning:",
      int(missing_after.sum()))

print("\nDuplicate Rows After Cleaning:",
      int(df.duplicated().sum()))

print("\nFinal Dataset Shape:", df.shape)

# ------------------------------------------------------------
# STEP 8: EXPORT CLEANED DATASET
# ------------------------------------------------------------

# Format dates consistently for CSV export
df["date_added"] = df["date_added"].dt.strftime("%Y-%m-%d")

df.to_csv(CLEANED_FILE, index=False)

print("\nCleaned dataset exported successfully!")
print("File Location:", CLEANED_FILE)

# ------------------------------------------------------------
# STEP 9: GENERATE DATA CLEANING REPORT
# ------------------------------------------------------------

report_data = [
    ["Original Records", len(pd.read_csv(INPUT_FILE))],
    ["Final Records", len(df)],
    ["Original Columns", len(df.columns)],
    ["Duplicate Rows Found", duplicates_before],
    ["Duplicate IDs Found", duplicate_ids],
    ["Missing Values Before Cleaning", int(missing_before.sum())],
    ["Missing Values After Cleaning", int(missing_after.sum())],
    ["Final Duplicate Rows", int(df.duplicated().sum())]
]

report = pd.DataFrame(
    report_data,
    columns=["Metric", "Value"]
)

report.to_csv(REPORT_FILE, index=False)

print("\nCleaning Report Generated:", REPORT_FILE)

print("\n" + "=" * 65)
print("       TASK 1 COMPLETED SUCCESSFULLY!")
print("=" * 65)
