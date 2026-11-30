# Netflix Movies and TV Shows
# Author: Steve Handy
# Professor: Dr. Afrand Agah
#
# Due Date: 2026-11-30

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


data_path = Path(__file__).resolve().parent / "dataset" / "netflix_titles.csv"
df = pd.read_csv(data_path)

type_counts = df["type"].value_counts()
movie_pct = type_counts.get("Movie", 0) / len(df) * 100

print(f"Total titles: {len(df)}")
print(f"Movies: {type_counts.get('Movie', 0)}")
print(f"TV Shows: {type_counts.get('TV Show', 0)}")
print(f"Movies as a percentage of all titles: {movie_pct:.2f}%")
print(f"More common type: {type_counts.idxmax()}")

# Split multiple country entries into separate rows.
countries = (
    df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)
countries = countries[countries.ne("")].value_counts()

print("\nTop 10 countries by title credits:")
print(countries.head(10))

largest = countries[countries.eq(countries.max())]
print("\nCountry or countries with the most title credits:")
print(largest)

# There are 6131 Movies in this dataset, and 2676 TV Shows. Movies account for 69.62% of total titles. United States leads this charge with 3690 titles compared to 1046 for India at second place. Top 10 countries are United States, India, United Kingdom, Canada, France, Japan, Spain, South Korea, Germany, and Mexico. Movies with multiple countries were split into separate rows.

yearly_counts = (
    pd.crosstab(df["release_year"], df["type"])
    .reindex(columns=["Movie", "TV Show"], fill_value=0)
    .sort_index()
)
yearly_counts["Total"] = yearly_counts["Movie"] + yearly_counts["TV Show"]

max_titles = yearly_counts["Total"].max()
peak_years = yearly_counts.index[yearly_counts["Total"].eq(max_titles)]

print("\nRelease year(s) with the most titles:")
for year in peak_years:
    print(f"{year}: {max_titles} titles")

for content_type in ["Movie", "TV Show"]:
    max_count = yearly_counts[content_type].max()
    years = yearly_counts.index[
        yearly_counts[content_type].eq(max_count)
    ]
    print(f"\n{content_type} peak year(s):")
    for year in years:
        print(f"{year}: {max_count} titles")

ax = yearly_counts[["Total", "Movie", "TV Show"]].plot(
    figsize=(12, 6), marker=",", markersize=4
)
ax.set(
    title="Netflix titles by Release Year",
    xlabel="Release year",
    ylabel="Number of titles",
)
ax.grid(True, alpha=0.3)
ax.legend(title="Content type")
plt.tight_layout()
plt.show()

# 2018 had the most releases in a year, at 1147 titles. Movie releases outnumbered TV Show releases most years, until approximated 2020.

movie_durations = df.loc[
    df["type"].eq("Movie"), ["title", "duration"]
].copy()

movie_durations["minutes"] = pd.to_numeric(
    movie_durations["duration"].str.extract(r"(\d+)")[0],
    errors="coerce",
)
movie_durations = movie_durations.dropna(subset=["minutes"])

average_minutes = movie_durations["minutes"].mean()
shortest_minutes = movie_durations["minutes"].min()
longest_minutes = movie_durations["minutes"].max()

print(f"\nAverage movie duration: {average_minutes:.2f} minutes")

print("\nShortest movie(s):")
print(
    movie_durations.loc[
        movie_durations["minutes"].eq(shortest_minutes),
        ["title", "minutes"],
    ].to_string(index=False)
)

print("\nLongest movie(s):")
print(
    movie_durations.loc[
        movie_durations["minutes"].eq(longest_minutes),
        ["title", "minutes"],
    ].to_string(index=False)
)

# Average movie runtime is 99.58 minutes, shortest is Silent at 3.0 minutes, and longest is Black Mirror Bandersnatch at 312.0 minutes.

genre_rows = (
    df.loc[df["listed_in"].notna(), ["show_id", "listed_in"]]
    .assign(genre=lambda rows: rows["listed_in"].str.split(","))
    .explode("genre")
)
genre_rows["genre"] = genre_rows["genre"].str.strip()
genre_rows = genre_rows.loc[genre_rows["genre"].ne("")]

genre_counts = (
    genre_rows.groupby("genre")["show_id"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nFive most common genres:")
print(genre_counts.head(5).to_string())

most_common = genre_counts.loc[genre_counts.eq(genre_counts.max())]
print("\nMost frequent genre(s):")
print(most_common.to_string())

# International movies is the most common genre in this dataset, with 2752 movies of this genre. The five most common genres are International Movies, Dramas, Comedies, International TV Shows, and documentaries.
