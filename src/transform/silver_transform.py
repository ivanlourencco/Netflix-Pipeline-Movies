import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parents[2]
BRONZE = BASE_PATH / "data/bronze"
SILVER = BASE_PATH / "data/silver"

def clean_movie():
  df = pd.read_csv(BRONZE / "movies.csv")

  df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
  )
  
  df = df.drop_duplicates()
  
  df["release_year"] = df["title"].str.extract(r'\((\d{4})\)')
  df["release_year"] = pd.to_numeric(df["release_year"], errors='coerce').astype('Int64')

  df["main_genre"] = df["genres"].str.split('|').str[0]
  df['genre_count'] = df['genres'].str.split('|').str.len()
  df['is_multigenre'] = df['genre_count'] > 1
  df["decade"] = ((df["release_year"] // 10) * 10).astype("Int64")

  df["main_genre"] = df["main_genre"].replace("(no genres listed)", pd.NA)
  df = df.drop(columns=["genres", "genre_count"])


  SILVER.mkdir(exist_ok=True, parents=True)
  df.to_csv(SILVER / "movies_cleaned.csv", index=False)
  
def clean_ratings():
    df = pd.read_csv(BRONZE / "ratings_for_additional_users.csv")
    
    df = df.dropna()

    df = df.drop_duplicates()
    df = df[(df["rating"] >=0) & (df["rating"] <= 5)]

    df.to_csv(SILVER / "ratings_cleaned.csv", index=False)

if __name__ == "__main__":
  clean_movie()
  clean_ratings()
  


  
