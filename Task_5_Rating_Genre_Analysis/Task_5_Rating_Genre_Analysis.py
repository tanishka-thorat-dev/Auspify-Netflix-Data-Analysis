
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# TASK 5: CONTENT RATING & GENRE ANALYSIS
# ==========================================

print("\n" + "=" * 55)
print("       NETFLIX CONTENT RATING & GENRE ANALYSIS")
print("=" * 55)

# 1. SET PROJECT PATHS
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "Task_1_Data_Cleaning"
    / "Output"
    / "Cleaned_Netflix_Dataset.csv"
)

OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. LOAD DATASET
df = pd.read_csv(INPUT_FILE)

print("\nDataset loaded successfully!")
print("Total records:", len(df))

# 3. CONTENT RATING ANALYSIS
print("\n========== 1. CONTENT RATING ANALYSIS ==========")

rating_data = df.dropna(subset=["rating"]).copy()

rating_counts = (
    rating_data["rating"]
    .value_counts()
    .reset_index()
)

rating_counts.columns = ["Rating", "Content_Count"]

print("\nContent distribution by rating:")
print(rating_counts.to_string(index=False))

rating_counts.to_csv(
    OUTPUT_DIR / "Content_Rating_Analysis.csv",
    index=False
)

# Rating distribution chart
fig1 = px.bar(
    rating_counts,
    x="Rating",
    y="Content_Count",
    color="Content_Count",
    title="Netflix Content Distribution by Rating",
    labels={
        "Rating": "Content Rating",
        "Content_Count": "Number of Titles"
    },
    text="Content_Count",
    color_continuous_scale="Teal"
)

fig1.update_layout(
    template="plotly_white",
    xaxis_title="Content Rating",
    yaxis_title="Number of Titles"
)

fig1.write_html(
    OUTPUT_DIR / "Rating_Distribution.html"
)

# 4. GENRE ANALYSIS
print("\n========== 2. GENRE ANALYSIS ==========")

genre_data = df.dropna(subset=["listed_in"]).copy()

genre_data["Genre"] = genre_data["listed_in"].str.split(",")

genre_data = genre_data.explode("Genre")

genre_data["Genre"] = genre_data["Genre"].str.strip()

genre_counts = (
    genre_data["Genre"]
    .value_counts()
    .reset_index()
)

genre_counts.columns = ["Genre", "Content_Count"]

print("\nTop 10 most common genres:")
print(genre_counts.head(10).to_string(index=False))

genre_counts.to_csv(
    OUTPUT_DIR / "Genre_Analysis.csv",
    index=False
)

# Top 10 genres chart
top_genres = genre_counts.head(10).sort_values(
    "Content_Count"
)

fig2 = px.bar(
    top_genres,
    x="Content_Count",
    y="Genre",
    orientation="h",
    color="Content_Count",
    title="Top 10 Most Common Netflix Genres",
    labels={
        "Content_Count": "Number of Titles",
        "Genre": "Genre"
    },
    text="Content_Count",
    color_continuous_scale="Teal"
)

fig2.update_layout(template="plotly_white")

fig2.write_html(
    OUTPUT_DIR / "Top_10_Genres.html"
)

# 5. RATING COMPARISON BY CONTENT TYPE
print("\n========== 3. RATING COMPARISON ==========")

type_rating = (
    rating_data
    .groupby(["type", "rating"])
    .size()
    .reset_index(name="Content_Count")
)

print("\nRating comparison across Movies and TV Shows:")
print(type_rating.to_string(index=False))

type_rating.to_csv(
    OUTPUT_DIR / "Rating_By_Content_Type.csv",
    index=False
)

fig3 = px.bar(
    type_rating,
    x="rating",
    y="Content_Count",
    color="type",
    barmode="group",
    title="Content Ratings: Movies vs TV Shows",
    labels={
        "rating": "Content Rating",
        "Content_Count": "Number of Titles",
        "type": "Content Type"
    },
    template="plotly_white"
)

fig3.write_html(
    OUTPUT_DIR / "Rating_Type_Comparison.html"
)

# 6. INTERACTIVE DASHBOARD
fig4 = px.sunburst(
    genre_data,
    path=["type", "Genre"],
    title="Netflix Content Type and Genre Distribution"
)

fig4.update_layout(
    template="plotly_white"
)

fig4.write_html(
    OUTPUT_DIR / "Netflix_Genre_Dashboard.html"
)

# 7. GENERATE BUSINESS INSIGHTS
print("\n========== 4. BUSINESS INSIGHTS ==========")

most_common_rating = rating_counts.iloc[0]["Rating"]
most_common_rating_count = rating_counts.iloc[0]["Content_Count"]

most_common_genre = genre_counts.iloc[0]["Genre"]
most_common_genre_count = genre_counts.iloc[0]["Content_Count"]

movie_count = (df["type"] == "Movie").sum()
tv_count = (df["type"] == "TV Show").sum()

print("\n1. Most common content rating:",
      most_common_rating)

print("   Number of titles:", most_common_rating_count)

print("\n2. Most common genre:",
      most_common_genre)

print("   Number of titles:", most_common_genre_count)

print("\n3. Total Movies:", movie_count)
print("4. Total TV Shows:", tv_count)

# 8. SAVE FINAL REPORT
report = f"""
=======================================================
       NETFLIX CONTENT RATING & GENRE ANALYSIS
=======================================================

DATASET OVERVIEW
----------------
Total Netflix Titles: {len(df)}
Movies: {movie_count}
TV Shows: {tv_count}

CONTENT RATING ANALYSIS
-----------------------
Most Common Rating: {most_common_rating}
Number of Titles: {most_common_rating_count}

Complete Rating Distribution:
{rating_counts.to_string(index=False)}

GENRE ANALYSIS
--------------
Most Common Genre: {most_common_genre}
Number of Titles: {most_common_genre_count}

Top 10 Genres:
{genre_counts.head(10).to_string(index=False)}

RATING COMPARISON
-----------------
{type_rating.to_string(index=False)}

BUSINESS INSIGHTS
-----------------
1. {most_common_rating} is the most frequently
   appearing content rating in this dataset.

2. {most_common_genre} is the most common genre
   based on the genre entries in the dataset.

3. Movies: {movie_count}
   TV Shows: {tv_count}

4. Rating distributions can help understand
   how Netflix categorizes its content.

5. Genre distribution can help identify
   popular content categories.

=======================================================
                 END OF REPORT
=======================================================
"""

with open(
    OUTPUT_DIR / "Rating_Genre_Analysis_Report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

# 9. FINAL SUMMARY
print("\n========== TASK 5 COMPLETED ==========")

print("\nAll output files saved in:")
print(OUTPUT_DIR)

print("\nGenerated files:")
for file in sorted(OUTPUT_DIR.iterdir()):
    print("-", file.name)

print("\nTask 5 completed successfully!")
