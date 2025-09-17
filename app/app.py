import streamlit as st
import pandas as pd
import sys, os

# ✅ Fix: make sure "scripts/" is visible for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scripts.data_cleaning import clean_metadata
from scripts.analysis import publications_by_year, top_journals, title_word_frequency

st.title("COVID-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research metadata")

# Load cleaned dataset
try:
    df = pd.read_csv("data/metadata_clean.csv")
except FileNotFoundError:
    st.error("⚠️ Cleaned dataset not found. Run `main.py` first to generate metadata_clean.csv.")
    st.stop()

df = clean_metadata(df)

# Filters
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select year range", min_year, max_year, (2019, 2020))
filtered = df[df["year"].between(*year_range)]

# Show sample data
st.subheader("📄 Sample Data")
st.dataframe(filtered.head(20))

# Charts
st.subheader("📊 Publications by Year")
st.bar_chart(publications_by_year(filtered))

st.subheader("🏛️ Top Journals")
st.bar_chart(top_journals(filtered, n=10))

st.subheader("🔤 Common Words in Titles")
word_freq = title_word_frequency(filtered, n=20)
st.write(word_freq)
