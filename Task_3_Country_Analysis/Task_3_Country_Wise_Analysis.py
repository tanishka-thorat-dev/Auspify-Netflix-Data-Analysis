
# ============================================================
# AUSPIFY TECHNOLOGIES INTERNSHIP
# TASK 3: COUNTRY-WISE NETFLIX CONTENT ANALYSIS
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# STEP 1: DEFINE FILE PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "Task_1_Data_Cleaning" /
    "Output" / "Cleaned_Netflix_Dataset.csv"
)

OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

COUNTRY_FILE = OUTPUT_DIR / "Country_Wise_Content_Count.csv"
TOP_COUNTRY_FILE = OUTPUT_DIR / "Top_10_Countries.csv"
CHART_FILE = OUTPUT_DIR / "Netflix_Country_Analysis.png"
REPORT_FILE = OUTPUT_DIR / "Country_Analysis_Report.txt"

print("=" * 65)
print("       AUSPIFY - COUNTRY-WISE NETFLIX CONTENT ANALYSIS")
print("=" * 65)

# ------------------------------------------------------------
# STEP 2: LOAD CLEANED DATASET
# ------------------------------------------------------------

print("\nSTEP 1: LOADING CLEANED DATASET")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

print("\nDataset loaded successfully!")
print("Total Records:", len(df))

# ------------------------------------------------------------
# STEP 3: EXTRACT AND CLEAN COUNTRY INFORMATION
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 2: EXTRACTING AND CLEANING COUNTRY INFORMATION")
print("=" * 65)

# Remove unnecessary spaces
df["country"] = df["country"].fillna("Unknown").astype(str).str.strip()

# Split multiple countries into separate rows
country_df = df.assign(
    country=df["country"].str.split(",")
).explode("country")

# Clean individual country names
country_df["country"] = country_df["country"].str.strip()

# Remove blank and unknown country entries from country analysis
country_df = country_df[
    (country_df["country"] != "") &
    (country_df["country"].str.lower() != "unknown")
].copy()

print("\nCountry information extracted successfully!")

print("\nTotal Country-Content Associations:",
      len(country_df))

print("\nNumber of Unique Countries:",
      country_df["country"].nunique())

# ------------------------------------------------------------
# STEP 4: CALCULATE CONTENT COUNT BY COUNTRY
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 3: CALCULATING CONTENT COUNT BY COUNTRY")
print("=" * 65)

country_counts = (
    country_df.groupby("country")["show_id"]
    .nunique()
    .reset_index(name="Total_Content")
    .sort_values("Total_Content", ascending=False)
)

country_counts = country_counts.reset_index(drop=True)

country_counts.index += 1
country_counts.index.name = "Rank"

print("\nCOUNTRY-WISE CONTENT COUNT:")
print(country_counts.to_string())

# Export complete country ranking
country_counts.to_csv(COUNTRY_FILE)

print("\nCountry-wise count saved:", COUNTRY_FILE)

# ------------------------------------------------------------
# STEP 5: IDENTIFY TOP 10 COUNTRIES
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 4: IDENTIFYING TOP 10 CONTENT-PRODUCING COUNTRIES")
print("=" * 65)

top_10 = country_counts.head(10).reset_index()

print("\nTOP 10 COUNTRIES:")
print(top_10.to_string(index=False))

top_10.to_csv(TOP_COUNTRY_FILE, index=False)

print("\nTop 10 ranking saved:", TOP_COUNTRY_FILE)

# ------------------------------------------------------------
# STEP 6: CONTENT TYPE ANALYSIS BY COUNTRY
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("CONTENT TYPE DISTRIBUTION BY TOP COUNTRIES")
print("=" * 65)

country_type = (
    country_df.groupby(["country", "type"])["show_id"]
    .nunique()
    .unstack(fill_value=0)
)

country_type = country_type.reindex(
    top_10["country"]
).fillna(0).astype(int)

print("\n", country_type.to_string())

# ------------------------------------------------------------
# STEP 7: CREATE VISUALIZATIONS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 5: CREATING COUNTRY ANALYSIS CHARTS")
print("=" * 65)

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(1, 2, figsize=(17, 7))

fig.suptitle(
    "NETFLIX COUNTRY-WISE CONTENT ANALYSIS",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Top 10 Countries
sns.barplot(
    data=top_10,
    x="Total_Content",
    y="country",
    hue="country",
    palette="viridis",
    legend=False,
    ax=axes[0]
)

axes[0].set_title(
    "Top 10 Countries by Netflix Content",
    fontsize=13,
    fontweight="bold"
)

axes[0].set_xlabel("Number of Titles")
axes[0].set_ylabel("Country")

# Add values to bars
for container in axes[0].containers:
    axes[0].bar_label(
        container,
        padding=4,
        fontsize=9
    )

# Chart 2: Movie vs TV Show distribution
country_type.plot(
    kind="bar",
    stacked=True,
    ax=axes[1],
    color=["#E50914", "#2878B5"],
    width=0.75
)

axes[1].set_title(
    "Movie vs TV Show Distribution",
    fontsize=13,
    fontweight="bold"
)

axes[1].set_xlabel("Country")
axes[1].set_ylabel("Number of Titles")
axes[1].tick_params(axis="x", rotation=45)
axes[1].legend(title="Content Type")

plt.tight_layout(rect=[0, 0, 1, 0.93])

plt.savefig(
    CHART_FILE,
    dpi=300,
    bbox_inches="tight"
)

print("\nDashboard saved:", CHART_FILE)

plt.show()

# ------------------------------------------------------------
# STEP 8: GENERATE BUSINESS INSIGHTS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 6: GENERATING BUSINESS INSIGHTS")
print("=" * 65)

highest_country = top_10.iloc[0]["country"]
highest_count = int(top_10.iloc[0]["Total_Content"])

lowest_country = top_10.iloc[-1]["country"]
lowest_count = int(top_10.iloc[-1]["Total_Content"])

print(f"\n1. Leading Country: {highest_country}")
print(f"   Total Content: {highest_count}")

print(f"\n2. Tenth Ranked Country: {lowest_country}")
print(f"   Total Content: {lowest_count}")

print(
    f"\n3. Countries with recorded content: "
    f"{country_counts['country'].nunique()}"
)

print(
    f"\n4. Country with the highest content count: "
    f"{highest_country}"
)

print(
    "\n5. The country-wise analysis shows how "
    "Netflix content is distributed geographically."
)

# ------------------------------------------------------------
# STEP 9: GENERATE FINAL REPORT
# ------------------------------------------------------------

report = f"""
AUSPIFY TECHNOLOGIES
NETFLIX COUNTRY-WISE CONTENT ANALYSIS REPORT

1. DATASET OVERVIEW
Total Netflix Records: {len(df)}
Unique Countries Analyzed: {country_counts['country'].nunique()}
Country-Content Associations: {len(country_df)}

2. TOP 10 CONTENT-PRODUCING COUNTRIES

{top_10.to_string(index=False)}

3. LEADING COUNTRY
Country: {highest_country}
Content Count: {highest_count}

4. TENTH RANKED COUNTRY
Country: {lowest_country}
Content Count: {lowest_count}

5. BUSINESS INSIGHTS

- {highest_country} has the highest number of
  Netflix titles in this dataset.

- Country-wise analysis helps understand the
  geographical distribution of Netflix content.

- Comparing Movies and TV Shows across countries
  helps identify differences in content availability.

6. CONCLUSION

The analysis identifies countries with the highest
Netflix content representation and compares their
Movie and TV Show distribution.

This information can support geographical content
analysis and business reporting.
"""

REPORT_FILE.write_text(report, encoding="utf-8")

print("\nReport saved:", REPORT_FILE)

print("\n" + "=" * 65)
print("       TASK 3 COMPLETED SUCCESSFULLY!")
print("=" * 65)
