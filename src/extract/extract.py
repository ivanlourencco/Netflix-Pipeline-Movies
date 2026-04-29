import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parents[2]
RAW_FILES = BASE_PATH / "data/raw"
BRONZE_PATH = BASE_PATH / "data/bronze"

def extract():
  BRONZE_PATH.mkdir(exist_ok=True, parents=True)
  for file in RAW_FILES.glob('*.csv'):
    df = pd.read_csv(file)
    
    out = BRONZE_PATH / file.name
    df.to_csv(out, index=False)

if __name__ == "__main__":
  extract()
  
