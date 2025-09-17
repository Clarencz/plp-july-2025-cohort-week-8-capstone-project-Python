from scripts.data_loading import load_metadata, explore_metadata
from scripts.data_cleaning import clean_metadata, save_cleaned
from scripts.analysis import publications_by_year, top_journals, title_word_frequency
from scripts.visualization import plot_publications_by_year, plot_top_journals, plot_wordcloud

def main():
    # Load and explore
    df = load_metadata()
    explore_metadata(df)

    # Clean
    df_clean = clean_metadata(df)
    save_cleaned(df_clean)

    # Analysis
    year_counts = publications_by_year(df_clean)
    journal_counts = top_journals(df_clean)
    word_freq = title_word_frequency(df_clean)

    print("\n🔹 Publications by Year:\n", year_counts)
    print("\n🔹 Top Journals:\n", journal_counts)
    print("\n🔹 Common Words in Titles:\n", word_freq)

    # Visualizations
    plot_publications_by_year(year_counts, save_path="report/figures/pubs_by_year.png")
    plot_top_journals(journal_counts, save_path="report/figures/top_journals.png")
    plot_wordcloud(word_freq, save_path="report/figures/wordcloud.png")

if __name__ == "__main__":
    main()
