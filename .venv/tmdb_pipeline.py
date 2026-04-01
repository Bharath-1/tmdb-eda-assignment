import requests
import pandas as pd
import sqlite3
import os
from dotenv import load_dotenv

# ------------------------------
# Load API Key from .env
# ------------------------------

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

if not API_KEY:
    raise ValueError("API Key not found. Check your .env file.")

BASE_URL = "https://api.themoviedb.org/3/discover/movie"

# ------------------------------
# Fetch Movies Data
# ------------------------------

movies_list = []

for page in range(1, 3):  # Fetch 2 pages (≈40 movies)

    params = {
        "api_key": API_KEY,
        "language": "en-US",
        "sort_by": "popularity.desc",
        "page": page
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:

        data = response.json()

        for movie in data["results"]:

            movies_list.append({
                "id": movie["id"],
                "title": movie["title"],
                "release_date": movie["release_date"],
                "popularity": movie["popularity"],
                "vote_average": movie["vote_average"],
                "vote_count": movie["vote_count"],
                "genre_ids": str(movie["genre_ids"]),
                "original_language": movie["original_language"]
            })

    else:
        print("Error:", response.status_code)

# ------------------------------
# Convert to DataFrame
# ------------------------------

movies_df = pd.DataFrame(movies_list)

print("Movies fetched:", len(movies_df))

# ------------------------------
# Save to SQLite Database
# ------------------------------

conn = sqlite3.connect("movies.db")

movies_df.to_sql(
    "movies",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Data saved to SQLite database.")