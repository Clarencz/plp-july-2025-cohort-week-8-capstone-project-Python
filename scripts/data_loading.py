import pandas as pd

def load_metadata(path="data/metadata.csv") -> pd.DataFrame:
    """Load metadata CSV into DataFrame."""
    df = pd.read_csv(path, low_memory=False)
    return df

def explore_metadata(df: pd.DataFrame):
    """Print basic exploration info."""
    print("🔹 Shape:", df.shape)
    print("\n🔹 Info:")
    print(df.info())
    print("\n🔹 Missing values (top 10):")
    print(df.isnull().sum().sort_values(ascending=False).head(10))
    print("\n🔹 Sample rows:")
    print(df.head())
