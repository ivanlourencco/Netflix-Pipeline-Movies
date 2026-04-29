import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parents[2]
SILVER_PATH = BASE_PATH / "data/silver"
GOLD_PATH = BASE_PATH / "data/gold"

def build_analytics():
  movies_df = pd.read_csv(SILVER_PATH / "movies_cleaned.csv")
  ratings_df = pd.read_csv(SILVER_PATH / "ratings_cleaned.csv")
  
  df = ratings_df.merge(movies_df, left_on="movieId", right_on="movieid", how='left')

  MIN_VOTES = 1000

  agg = (
      df.groupby(["title", "release_year", "main_genre", "decade"])
      .agg(
          avg_rating=("rating", "mean"),
          total_votes=("rating", "count")
      )
      .reset_index()
  )

  agg = agg[agg['total_votes'] >= MIN_VOTES]
  agg = agg.sort_values(by='avg_rating', ascending=False)

  GOLD_PATH.mkdir(parents=True, exist_ok=True)
  

  agg.to_csv(GOLD_PATH / "best_movies.csv", index=False)

if __name__ == "__main__":
  build_analytics()
