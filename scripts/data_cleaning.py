import pandas as pd

def clean_metadata(df: pd.DataFrame) -> pd.DataFrame:
    """Clean metadata: handle missing, convert dates, add word counts."""
    df = df.copy()
    # Convert dates
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    # Handle missing abstracts
    df["abstract"] = df["abstract"].fillna("")
    # Add abstract word count
    df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))
    return df

def save_cleaned(df: pd.DataFrame, path="data/metadata_clean.csv"):
    df.to_csv(path, index=False)
    print(f"✅ Cleaned dataset saved to {path}")
