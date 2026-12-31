
# ============================================================
# AUSPIFY TECHNOLOGIES INTERNSHIP
# TASK 4: TREND ANALYSIS BY RELEASE YEAR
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

YEARLY_FILE = OUTPUT_DIR / "Yearly_Content_Releases.csv"
TREND_FILE = OUTPUT_DIR / "Yearly_Growth_Analysis.csv"
CHART_FILE = OUTPUT_DIR / "Netflix_Release_Year_Trend.png"
REPORT_FILE = OUTPUT_DIR / "Release_Year_Trend_Report.txt"

print("=" * 65)
print("       AUSPIFY - NETFLIX RELEASE YEAR TREND ANALYSIS")
print("=" * 65)

# ------------------------------------------------------------
# STEP 2: LOAD CLEANED DATASET
# ------------------------------------------------------------

print("\nSTEP 1: LOADING CLEANED DATASET")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

print("\nDataset loaded successfully!")
print("Total Records:", len(df))

# ------------------------------------------------------------
# STEP 3: ORGANIZE CONTENT BY RELEASE YEAR
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 2: ORGANIZING CONTENT BY RELEASE YEAR")
print("=" * 65)

df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# Remove records without a valid release year
year_df = df.dropna(subset=["release_year"]).copy()

year_df["release_year"] = (
    year_df["release_year"].astype(int)
)

# Count titles by release year
yearly_content = (
    year_df.groupby("release_year")["show_id"]
    .nunique()
    .reset_index(name="Total_Content")
    .sort_values("release_year")
)

print("\nYear-wise content data:")
print(yearly_content.to_string(index=False))

yearly_content.to_csv(YEARLY_FILE, index=False)

print("\nYearly data saved:", YEARLY_FILE)

# ------------------------------------------------------------
# STEP 4: CALCULATE YEARLY CONTENT RELEASES
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 3: CALCULATING YEARLY RELEASES")
print("=" * 65)

print("\nTotal Years Analyzed:", len(yearly_content))

highest_row = yearly_content.loc[
    yearly_content["Total_Content"].idxmax()
]

lowest_row = yearly_content.loc[
    yearly_content["Total_Content"].idxmin()
]

print(
    f"\nYear with Highest Releases: "
    f"{int(highest_row['release_year'])}"
)

print(
    f"Highest Number of Titles: "
    f"{int(highest_row['Total_Content'])}"
)

print(
    f"\nYear with Lowest Releases: "
    f"{int(lowest_row['release_year'])}"
)

print(
    f"Lowest Number of Titles: "
    f"{int(lowest_row['Total_Content'])}"
)

# ------------------------------------------------------------
# STEP 5: CALCULATE YEARLY GROWTH AND DECLINE
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 4: IDENTIFYING GROWTH AND DECLINE")
print("=" * 65)

yearly_content["Previous_Year_Content"] = (
    yearly_content["Total_Content"].shift(1)
)

yearly_content["Content_Change"] = (
    yearly_content["Total_Content"].diff()
)

yearly_content["Growth_Percentage"] = (
    yearly_content["Total_Content"]
    .pct_change()
    .mul(100)
    .round(2)
)

yearly_content["Trend"] = yearly_content[
    "Content_Change"
].apply(
    lambda x:
    "Growth" if x > 0
    else "Decline" if x < 0
    else "No Change"
    if pd.notna(x)
    else "First Year"
)

yearly_content.to_csv(TREND_FILE, index=False)

print("\nYearly Growth Analysis:")
print(yearly_content.tail(15).to_string(index=False))

print("\nGrowth analysis saved:", TREND_FILE)

# ------------------------------------------------------------
# STEP 6: ANALYZE MOVIES AND TV SHOWS BY YEAR
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("CONTENT TYPE TREND ANALYSIS")
print("=" * 65)

content_type_trend = (
    year_df.groupby(["release_year", "type"])["show_id"]
    .nunique()
    .unstack(fill_value=0)
)

print("\nRecent Years - Movie vs TV Show:")
print(content_type_trend.tail(10).to_string())

# ------------------------------------------------------------
# STEP 7: CREATE TREND VISUALIZATIONS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 5: CREATING TREND VISUALIZATIONS")
print("=" * 65)

sns.set_theme(style="whitegrid")

# Use 1990 onwards for a clearer modern trend chart.
# All available years remain in the exported CSV.
chart_data = yearly_content[
    yearly_content["release_year"] >= 1990
].copy()

fig, axes = plt.subplots(2, 1, figsize=(15, 11))

fig.suptitle(
    "NETFLIX CONTENT RELEASE YEAR TREND ANALYSIS",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Overall yearly releases
sns.lineplot(
    data=chart_data,
    x="release_year",
    y="Total_Content",
    marker="o",
    linewidth=2.5,
    color="#E50914",
    ax=axes[0]
)

axes[0].set_title(
    "Netflix Content Releases by Year",
    fontsize=14,
    fontweight="bold"
)

axes[0].set_xlabel("Release Year")
axes[0].set_ylabel("Number of Titles")

# Chart 2: Movie and TV Show trends
content_type_chart = (
    content_type_trend.loc[
        content_type_trend.index >= 1990
    ]
)

content_type_chart.plot(
    kind="line",
    marker="o",
    linewidth=2,
    ax=axes[1],
    color=["#E50914", "#2878B5"]
)

axes[1].set_title(
    "Movies vs TV Shows by Release Year",
    fontsize=14,
    fontweight="bold"
)

axes[1].set_xlabel("Release Year")
axes[1].set_ylabel("Number of Titles")
axes[1].legend(title="Content Type")

plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    CHART_FILE,
    dpi=300,
    bbox_inches="tight"
)

print("\nTrend dashboard saved:", CHART_FILE)

plt.show()

# ------------------------------------------------------------
# STEP 8: GENERATE BUSINESS INSIGHTS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("STEP 6: GENERATING BUSINESS INSIGHTS")
print("=" * 65)

print(
    f"\n1. Highest content release year: "
    f"{int(highest_row['release_year'])}"
)

print(
    f"2. Number of titles in that year: "
    f"{int(highest_row['Total_Content'])}"
)

print(
    f"\n3. Total years analyzed: "
    f"{len(yearly_content)}"
)

print(
    "\n4. The yearly trend helps identify periods "
    "of increased and decreased content releases."
)

# Identify the strongest growth year
growth_data = yearly_content.dropna(
    subset=["Growth_Percentage"]
)

if not growth_data.empty:
    strongest_growth = growth_data.loc[
        growth_data["Growth_Percentage"].idxmax()
    ]

    print(
        f"\n5. Strongest percentage growth year: "
        f"{int(strongest_growth['release_year'])}"
    )

    print(
        f"   Growth: "
        f"{strongest_growth['Growth_Percentage']:.2f}%"
    )

# ------------------------------------------------------------
# STEP 9: SAVE FINAL REPORT
# ------------------------------------------------------------

report = f"""
AUSPIFY TECHNOLOGIES
NETFLIX RELEASE YEAR TREND ANALYSIS REPORT

1. DATASET OVERVIEW
Total Original Records: {len(df)}
Records with Valid Release Years: {len(year_df)}
Years Analyzed: {len(yearly_content)}

2. HIGHEST CONTENT RELEASE YEAR
Year: {int(highest_row['release_year'])}
Number of Titles: {int(highest_row['Total_Content'])}

3. LOWEST CONTENT RELEASE YEAR
Year: {int(lowest_row['release_year'])}
Number of Titles: {int(lowest_row['Total_Content'])}

4. STRONGEST GROWTH YEAR
{strongest_growth.to_string() if not growth_data.empty else 'Not available'}

5. BUSINESS INSIGHTS
- Release year analysis shows how content is
  distributed across different years.

- Yearly comparisons help identify growth
  and decline patterns.

- Comparing Movies and TV Shows helps
  understand differences in content trends.

6. CONCLUSION
This analysis examines Netflix content releases
over time using yearly aggregation, trend
identification and visualizations.

Note: Release year represents the original
content release year, not the Netflix date added.
"""

REPORT_FILE.write_text(report, encoding="utf-8")

print("\nFinal report saved:", REPORT_FILE)

print("\n" + "=" * 65)
print("       TASK 4 COMPLETED SUCCESSFULLY!")
print("=" * 65)
