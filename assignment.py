from pathlib import Path

import numpy as np
import pandas as pd


# Load the dataset from the same folder as this Python file
DATA_FILE = Path(__file__).parent / "movies.csv"
df = pd.read_csv(DATA_FILE)

print("FIRST 5 MOVIES")
print(df.head())

# NUMPY OPERATIONS
ratings = np.array(df["imdb_rating"].dropna())

print("\nFIRST 10 MOVIE RATINGS")
print(ratings[:10])

print("\nNUMPY MATHEMATICAL OPERATIONS")
print("Maximum Rating:", np.max(ratings))
print("Minimum Rating:", np.min(ratings))
print("Average Rating:", round(np.mean(ratings), 2))

# PANDAS DATAFRAME OPERATIONS
print("\nDATAFRAME INFORMATION")
df.info()

print("\nFIRST 5 MOVIE TITLES")
print(df["title_x"].head())

print("\nMOVIES WITH RATING ABOVE 8")
print(df.loc[df["imdb_rating"] > 8, ["title_x", "imdb_rating"]])

print("\nTOP 10 MOVIES BY IMDb RATING")
top_movies = df.sort_values("imdb_rating", ascending=False)
print(top_movies[["title_x", "imdb_rating"]].head(10))

print("\nMISSING VALUES IN EACH COLUMN")
print(df.isnull().sum())
