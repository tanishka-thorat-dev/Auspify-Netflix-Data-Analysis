
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path

# ==========================================================
# TASK 6: NETFLIX BUSINESS INSIGHTS REPORT
# ==========================================================

print("\n" + "=" * 65)
print("          NETFLIX BUSINESS INSIGHTS REPORT")
print("=" * 65)

# 1. PROJECT PATHS
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "Task_1_Data_Cleaning"
    / "Output"
    / "Cleaned_Netflix_Dataset.csv"
)

OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. LOAD DATA
df = pd.read_csv(INPUT_FILE)

print("\nDataset loaded successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# Convert relevant columns to numeric
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# Clean text fields
for column in ["type", "country", "rating", "listed_in"]:
    if column in df.columns:
        df[column] = df[column].astype("string").str.strip()

# ==========================================================
# 3. EXPLORATORY DATA ANALYSIS
# ==========================================================

print("\n========== 1. EXPLORATORY DATA ANALYSIS ==========")

total_titles = len(df)
total_movies = (df["type"] == "Movie").sum()
total_tv_shows = (df["type"] == "TV Show").sum()
unique_countries = df["country"].nunique()
unique_genres = (
    df["listed_in"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .nunique()
)

missing_values = df.isnull().sum()
duplicate_records = df.duplicated().sum()

print("\nDataset Overview")
print("----------------")
print("Total titles:", total_titles)
print("Movies:", total_movies)
print("TV Shows:", total_tv_shows)
print("Unique country entries:", unique_countries)
print("Unique genres:", unique_genres)
print("Duplicate records:", duplicate_records)

print("\nMissing Values:")
print(missing_values[missing_values > 0].to_string())

# Save EDA summary
eda_summary = pd.DataFrame({
    "Metric": [
        "Total Titles",
        "Total Movies",
        "Total TV Shows",
        "Unique Country Entries",
        "Unique Genres",
        "Duplicate Records",
        "Total Missing Values"
    ],
    "Value": [
        total_titles,
        total_movies,
        total_tv_shows,
        unique_countries,
        unique_genres,
        duplicate_records,
        int(missing_values.sum())
    ]
})

eda_summary.to_csv(
    OUTPUT_DIR / "EDA_Summary.csv",
    index=False
)

# ==========================================================
# 4. CONTENT TYPE ANALYSIS
# ==========================================================

print("\n========== 2. CONTENT TYPE ANALYSIS ==========")

type_counts = (
    df["type"]
    .value_counts()
    .reset_index()
)

type_counts.columns = ["Content_Type", "Count"]

print(type_counts.to_string(index=False))

type_counts.to_csv(
    OUTPUT_DIR / "Content_Type_Analysis.csv",
    index=False
)

# ==========================================================
# 5. COUNTRY-WISE ANALYSIS
# ==========================================================

print("\n========== 3. COUNTRY-WISE ANALYSIS ==========")

country_data = df.dropna(subset=["country"]).copy()

country_data["Country"] = country_data["country"].str.split(",")

country_data = country_data.explode("Country")
country_data["Country"] = country_data["Country"].str.strip()

country_data = country_data[
    country_data["Country"] != ""
]

country_counts = (
    country_data["Country"]
    .value_counts()
    .reset_index()
)

country_counts.columns = ["Country", "Content_Count"]

top_countries = country_counts.head(10)

print("\nTop 10 Countries:")
print(top_countries.to_string(index=False))

country_counts.to_csv(
    OUTPUT_DIR / "Country_Wise_Analysis.csv",
    index=False
)

# ==========================================================
# 6. RELEASE YEAR TREND ANALYSIS
# ==========================================================

print("\n========== 4. RELEASE YEAR TREND ANALYSIS ==========")

year_data = df.dropna(subset=["release_year"]).copy()

yearly_counts = (
    year_data.groupby("release_year")
    .size()
    .reset_index(name="Content_Count")
    .sort_values("release_year")
)

yearly_counts["release_year"] = (
    yearly_counts["release_year"].astype(int)
)

print("\nLatest 10 Release-Year Records:")
print(yearly_counts.tail(10).to_string(index=False))

yearly_counts.to_csv(
    OUTPUT_DIR / "Yearly_Content_Analysis.csv",
    index=False
)

# ==========================================================
# 7. GENRE ANALYSIS
# ==========================================================

print("\n========== 5. GENRE ANALYSIS ==========")

genre_data = df.dropna(subset=["listed_in"]).copy()

genre_data["Genre"] = genre_data["listed_in"].str.split(",")

genre_data = genre_data.explode("Genre")
genre_data["Genre"] = genre_data["Genre"].str.strip()

genre_data = genre_data[genre_data["Genre"] != ""]

genre_counts = (
    genre_data["Genre"]
    .value_counts()
    .reset_index()
)

genre_counts.columns = ["Genre", "Content_Count"]

top_genres = genre_counts.head(10)

print("\nTop 10 Genres:")
print(top_genres.to_string(index=False))

genre_counts.to_csv(
    OUTPUT_DIR / "Genre_Analysis.csv",
    index=False
)

# ==========================================================
# 8. CONTENT RATING ANALYSIS
# ==========================================================

print("\n========== 6. CONTENT RATING ANALYSIS ==========")

rating_data = df.dropna(subset=["rating"]).copy()

rating_counts = (
    rating_data["rating"]
    .value_counts()
    .reset_index()
)

rating_counts.columns = ["Rating", "Content_Count"]

print("\nContent Ratings:")
print(rating_counts.to_string(index=False))

rating_counts.to_csv(
    OUTPUT_DIR / "Rating_Analysis.csv",
    index=False
)

# ==========================================================
# 9. BUSINESS INSIGHTS
# ==========================================================

print("\n========== 7. BUSINESS INSIGHTS ==========")

most_common_type = type_counts.iloc[0]["Content_Type"]
most_common_country = country_counts.iloc[0]["Country"]
most_common_genre = genre_counts.iloc[0]["Genre"]
most_common_rating = rating_counts.iloc[0]["Rating"]

latest_release_year = int(yearly_counts["release_year"].max())

latest_year_count = int(
    yearly_counts.loc[
        yearly_counts["release_year"] == latest_release_year,
        "Content_Count"
    ].iloc[0]
)

top_country_count = int(country_counts.iloc[0]["Content_Count"])
top_genre_count = int(genre_counts.iloc[0]["Content_Count"])
top_rating_count = int(rating_counts.iloc[0]["Content_Count"])

movie_percentage = (
    total_movies / total_titles * 100 if total_titles else 0
)

tv_percentage = (
    total_tv_shows / total_titles * 100 if total_titles else 0
)

insights = [
    f"{most_common_type} is the most common content type.",
    f"{most_common_country} has the highest number of country-tagged titles.",
    f"{most_common_genre} is the most frequently listed genre.",
    f"{most_common_rating} is the most common content rating.",
    f"{latest_release_year} is the latest release year in the dataset.",
    f"Movies account for {movie_percentage:.2f}% of all titles.",
    f"TV Shows account for {tv_percentage:.2f}% of all titles."
]

for number, insight in enumerate(insights, start=1):
    print(f"{number}. {insight}")

# ==========================================================
# 10. CREATE INTERACTIVE BUSINESS DASHBOARD
# ==========================================================

print("\n========== 8. CREATING INTERACTIVE DASHBOARD ==========")

fig = make_subplots(
    rows=3,
    cols=2,
    subplot_titles=(
        "Movies vs TV Shows",
        "Top 10 Content-Producing Countries",
        "Netflix Releases by Year",
        "Top 10 Genres",
        "Content Rating Distribution",
        "Top Countries: Content Share"
    ),
    specs=[
        [{"type": "pie"}, {"type": "bar"}],
        [{"type": "scatter"}, {"type": "bar"}],
        [{"type": "bar"}, {"type": "pie"}]
    ],
    vertical_spacing=0.12,
    horizontal_spacing=0.12
)

# Chart 1: Content type distribution
fig.add_trace(
    go.Pie(
        labels=type_counts["Content_Type"],
        values=type_counts["Count"],
        hole=0.45,
        name="Content Type"
    ),
    row=1, col=1
)

# Chart 2: Top countries
fig.add_trace(
    go.Bar(
        x=top_countries["Content_Count"],
        y=top_countries["Country"],
        orientation="h",
        name="Countries"
    ),
    row=1, col=2
)

# Chart 3: Yearly release trend
fig.add_trace(
    go.Scatter(
        x=yearly_counts["release_year"],
        y=yearly_counts["Content_Count"],
        mode="lines+markers",
        name="Yearly Releases"
    ),
    row=2, col=1
)

# Chart 4: Top genres
fig.add_trace(
    go.Bar(
        x=top_genres["Content_Count"],
        y=top_genres["Genre"],
        orientation="h",
        name="Genres"
    ),
    row=2, col=2
)

# Chart 5: Rating distribution
fig.add_trace(
    go.Bar(
        x=rating_counts["Rating"],
        y=rating_counts["Content_Count"],
        name="Ratings"
    ),
    row=3, col=1
)

# Chart 6: Top country content share
fig.add_trace(
    go.Pie(
        labels=top_countries["Country"],
        values=top_countries["Content_Count"],
        hole=0.35,
        name="Country Share"
    ),
    row=3, col=2
)

fig.update_layout(
    title={
        "text": "NETFLIX – BUSINESS INTELLIGENCE DASHBOARD",
        "x": 0.5,
        "xanchor": "center"
    },
    height=1250,
    template="plotly_white",
    showlegend=True
)

fig.update_yaxes(autorange="reversed", row=1, col=2)
fig.update_yaxes(autorange="reversed", row=2, col=2)

dashboard_file = OUTPUT_DIR / "Netflix_Business_Dashboard.html"

fig.write_html(
    dashboard_file,
    include_plotlyjs=True
)

# ==========================================================
# 11. GENERATE FINAL BUSINESS REPORT
# ==========================================================

print("\n========== 9. GENERATING FINAL REPORT ==========")

report = f"""
================================================================
                 NETFLIX BUSINESS INSIGHTS REPORT
================================================================

1. EXECUTIVE SUMMARY
--------------------
This report analyzes the Netflix dataset to understand its
content distribution, geographical presence, release trends,
genres and content ratings.

Total Titles Analyzed: {total_titles}

2. DATASET OVERVIEW
-------------------
Total Movies: {total_movies}
Total TV Shows: {total_tv_shows}
Unique Country Entries: {unique_countries}
Unique Genres: {unique_genres}
Duplicate Records: {duplicate_records}
Total Missing Values: {int(missing_values.sum())}

3. CONTENT TYPE ANALYSIS
------------------------
{type_counts.to_string(index=False)}

Movies Percentage: {movie_percentage:.2f}%
TV Shows Percentage: {tv_percentage:.2f}%

4. COUNTRY-WISE ANALYSIS
------------------------
Top 10 Countries:

{top_countries.to_string(index=False)}

Highest Content Country: {most_common_country}
Country-Tagged Titles: {top_country_count}

5. RELEASE YEAR TREND ANALYSIS
------------------------------
Latest Release Year: {latest_release_year}
Titles Released in Latest Year: {latest_year_count}

Latest Release-Year Records:

{yearly_counts.tail(10).to_string(index=False)}

6. GENRE ANALYSIS
-----------------
Most Common Genre: {most_common_genre}
Genre Entries: {top_genre_count}

Top 10 Genres:

{top_genres.to_string(index=False)}

7. CONTENT RATING ANALYSIS
--------------------------
Most Common Rating: {most_common_rating}
Titles with this Rating: {top_rating_count}

Rating Distribution:

{rating_counts.to_string(index=False)}

8. KEY BUSINESS INSIGHTS
------------------------
""" + "\n".join(
    f"{i}. {insight}" for i, insight in enumerate(insights, start=1)
) + """

9. BUSINESS RECOMMENDATIONS
---------------------------
1. Use content-type distribution to understand the balance
   between Movies and TV Shows.

2. Study country-wise content availability to identify
   geographical strengths and possible expansion areas.

3. Monitor release-year patterns to understand how the
   dataset's content is distributed over time.

4. Use genre analysis to identify frequently represented
   content categories.

5. Use rating analysis to understand the audience
   classifications represented in the dataset.

Note: These are analytical recommendations based on the
available dataset. They do not establish actual viewer
preferences, popularity, profitability or future demand.

10. CONCLUSION
--------------
The analysis brings together content type, country,
release-year, genre and rating information to provide
a structured overview of the Netflix dataset.

The interactive dashboard and exported analysis files
support further exploration and business reporting.

================================================================
                    END OF REPORT
================================================================
"""

report_file = OUTPUT_DIR / "Netflix_Business_Insights_Report.txt"

with open(report_file, "w", encoding="utf-8") as file:
    file.write(report)

# ==========================================================
# 12. FINAL OUTPUT
# ==========================================================

print("\n" + "=" * 65)
print("             TASK 6 COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("\nOutput folder:", OUTPUT_DIR)

print("\nGenerated Files:")

for file in sorted(OUTPUT_DIR.iterdir()):
    print("-", file.name)

print("\nOpen Netflix_Business_Dashboard.html in your browser.")
print("Read Netflix_Business_Insights_Report.txt for the final report.")
