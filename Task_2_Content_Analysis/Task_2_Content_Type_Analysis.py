
# ============================================================
# AUSPIFY TECHNOLOGIES INTERNSHIP
# TASK 2: CONTENT TYPE ANALYSIS DASHBOARD
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# STEP 1: FILE PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "Task_1_Data_Cleaning" /
    "Output" / "Cleaned_Netflix_Dataset.csv"
)

OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CHART_FILE = OUTPUT_DIR / "Netflix_Content_Dashboard.png"
REPORT_FILE = OUTPUT_DIR / "Content_Analysis_Report.txt"
SUMMARY_FILE = OUTPUT_DIR / "Content_Type_Summary.csv"

print("=" * 60)
print("       AUSPIFY - NETFLIX CONTENT TYPE ANALYSIS")
print("=" * 60)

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
# STEP 3: COUNT MOVIES AND TV SHOWS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("STEP 2: CONTENT TYPE DISTRIBUTION")
print("=" * 60)

content_counts = df["type"].value_counts()

total_content = len(df)

movies = int(content_counts.get("Movie", 0))
tv_shows = int(content_counts.get("TV Show", 0))

movie_percentage = (movies / total_content) * 100
tv_percentage = (tv_shows / total_content) * 100

print("\nTotal Movies:", movies)
print("Total TV Shows:", tv_shows)
print("Total Content:", total_content)

print("\nMovie Percentage:", round(movie_percentage, 2), "%")
print("TV Show Percentage:", round(tv_percentage, 2), "%")

# ------------------------------------------------------------
# STEP 4: CREATE SUMMARY TABLE
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("STEP 3: CONTENT SUMMARY")
print("=" * 60)

summary = pd.DataFrame({
    "Content Type": ["Movie", "TV Show"],
    "Total Count": [movies, tv_shows],
    "Percentage": [
        round(movie_percentage, 2),
        round(tv_percentage, 2)
    ]
})

print("\n", summary.to_string(index=False))

summary.to_csv(SUMMARY_FILE, index=False)

# ------------------------------------------------------------
# STEP 5: CREATE VISUALIZATIONS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("STEP 4: CREATING VISUALIZATIONS")
print("=" * 60)

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(
    1, 2,
    figsize=(15, 6)
)

fig.suptitle(
    "NETFLIX CONTENT TYPE ANALYSIS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# Bar Chart
colors = ["#E50914", "#1F77B4"]

sns.barplot(
    x=["Movies", "TV Shows"],
    y=[movies, tv_shows],
    hue=["Movies", "TV Shows"],
    palette=colors,
    legend=False,
    ax=axes[0]
)

axes[0].set_title(
    "Movies vs TV Shows",
    fontsize=14,
    fontweight="bold"
)

axes[0].set_xlabel("Content Type")
axes[0].set_ylabel("Number of Titles")

for i, value in enumerate([movies, tv_shows]):
    axes[0].text(
        i,
        value,
        f"{value:,}",
        ha="center",
        va="bottom",
        fontweight="bold"
    )

# Pie Chart
axes[1].pie(
    [movies, tv_shows],
    labels=["Movies", "TV Shows"],
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    explode=(0.04, 0.04),
    textprops={"fontsize": 11}
)

axes[1].set_title(
    "Content Percentage Distribution",
    fontsize=14,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.92])

plt.savefig(
    CHART_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nDashboard saved:", CHART_FILE)

# ------------------------------------------------------------
# STEP 6: GENERATE BUSINESS INSIGHTS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("STEP 5: KEY BUSINESS INSIGHTS")
print("=" * 60)

if movies > tv_shows:
    difference = movies - tv_shows
    dominant = "Movies"

    print(
        f"\nMovies dominate the Netflix catalogue "
        f"with {movies:,} titles."
    )

    print(
        f"There are {difference:,} more Movies "
        f"than TV Shows."
    )

elif tv_shows > movies:
    difference = tv_shows - movies
    dominant = "TV Shows"

    print(
        f"\nTV Shows dominate the Netflix catalogue "
        f"with {tv_shows:,} titles."
    )

    print(
        f"There are {difference:,} more TV Shows "
        f"than Movies."
    )

else:
    dominant = "Equal distribution"

    print("\nMovies and TV Shows have equal representation.")

print(
    f"\nMovies represent {movie_percentage:.2f}% "
    f"of the catalogue."
)

print(
    f"TV Shows represent {tv_percentage:.2f}% "
    f"of the catalogue."
)

print("\nTotal titles analyzed:", total_content)

# ------------------------------------------------------------
# STEP 7: SAVE ANALYSIS REPORT
# ------------------------------------------------------------

report = f"""
AUSPIFY TECHNOLOGIES
NETFLIX CONTENT TYPE ANALYSIS REPORT

1. DATASET OVERVIEW
Total Content: {total_content}

2. CONTENT DISTRIBUTION
Movies: {movies}
TV Shows: {tv_shows}

3. CONTENT PERCENTAGES
Movies: {movie_percentage:.2f}%
TV Shows: {tv_percentage:.2f}%

4. KEY FINDINGS
Dominant Content Type: {dominant}

5. CONCLUSION
The analysis compares the distribution of Movies
and TV Shows in the Netflix dataset.

Movies account for {movie_percentage:.2f}% of the catalogue,
while TV Shows account for {tv_percentage:.2f}%.
"""

REPORT_FILE.write_text(report, encoding="utf-8")

print("\nAnalysis report saved:", REPORT_FILE)

print("\n" + "=" * 60)
print("       TASK 2 COMPLETED SUCCESSFULLY!")
print("=" * 60)