"""
Calcul de similarité entre définitions avec TF-IDF et similarité cosinus.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_PATH = BASE_DIR / "outputs" / "cleaned_definitions.csv"
MATRIX_PATH = BASE_DIR / "outputs" / "similarity_matrix.csv"
FIGURE_PATH = BASE_DIR / "outputs" / "similarity_heatmap.png"

def main() -> None:
    df = pd.read_csv(INPUT_PATH)

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf = vectorizer.fit_transform(df["clean_definition"])
    similarity = cosine_similarity(tfidf)

    labels = [f"{row.year}_{str(row.source)[:12]}" for row in df.itertuples()]
    sim_df = pd.DataFrame(similarity, index=labels, columns=labels)
    sim_df.to_csv(MATRIX_PATH)

    plt.figure(figsize=(9, 7))
    sns.heatmap(sim_df, annot=True, cmap="Blues", fmt=".2f")
    plt.title("Similarité cosinus entre définitions")
    plt.tight_layout()
    plt.savefig(FIGURE_PATH, dpi=300)

    print(f"Matrice de similarité sauvegardée : {MATRIX_PATH}")
    print(f"Heatmap sauvegardée : {FIGURE_PATH}")

if __name__ == "__main__":
    main()
