import matplotlib.pyplot as plt
from wordcloud import WordCloud

def plot_publications_by_year(year_counts, save_path=None):
    plt.figure(figsize=(8, 4))
    year_counts.plot(kind="bar", color="skyblue")
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    if save_path:
        plt.savefig(save_path)
    plt.show()

def plot_top_journals(journal_counts, save_path=None):
    plt.figure(figsize=(8, 4))
    journal_counts.plot(kind="barh", color="orange")
    plt.title("Top Journals")
    plt.xlabel("Publications")
    if save_path:
        plt.savefig(save_path)
    plt.show()

def plot_wordcloud(word_freq, save_path=None):
    wc = WordCloud(width=800, height=400, background_color="white").generate_from_frequencies(word_freq)
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    if save_path:
        plt.savefig(save_path)
    plt.show()
