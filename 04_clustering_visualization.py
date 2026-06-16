"""
Clustering hiérarchique des définitions à partir de représentations TF-IDF.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.cluster.hierarchy import dendrogram, linkage

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_PATH = BASE_DIR / "outputs" / "cleaned_definitions.csv"
FIGURE_PATH = BASE_DIR / "outputs" / "definition_dendrogram.png"

def main() -> None:
    df = pd.read_csv(INPUT_PATH)

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf = vectorizer.fit_transform(df["clean_definition"]).toarray()

    labels = [f"{row.year} - {row.source}" for row in df.itertuples()]
    linked = linkage(tfidf, method="ward")

    plt.figure(figsize=(12, 6))
    dendrogram(linked, labels=labels, leaf_rotation=45)
    plt.title("Clustering hiérarchique des définitions")
    plt.ylabel("Distance")
    plt.tight_layout()
    plt.savefig(FIGURE_PATH, dpi=300)

    print(f"Dendrogramme sauvegardé : {FIGURE_PATH}")

if __name__ == "__main__":
    main()
