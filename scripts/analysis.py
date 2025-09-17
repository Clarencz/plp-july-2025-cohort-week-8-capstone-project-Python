import pandas as pd
from collections import Counter

def publications_by_year(df: pd.DataFrame):
    return df["year"].value_counts().sort_index()

def top_journals(df: pd.DataFrame, n=10):
    return df["journal"].value_counts().head(n)

def title_word_frequency(df: pd.DataFrame, n=20):
    titles = " ".join(df["title"].dropna().astype(str)).lower().split()
    common = Counter(titles).most_common(n)
    return dict(common)
