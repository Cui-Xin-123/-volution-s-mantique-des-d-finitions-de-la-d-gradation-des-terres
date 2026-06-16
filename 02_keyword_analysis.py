"""
Analyse lexicale : extraction des termes les plus fréquents.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_PATH = BASE_DIR / "outputs" / "cleaned_definitions.csv"
KEYWORDS_PATH = BASE_DIR / "outputs" / "top_keywords.csv"
FIGURE_PATH = BASE_DIR / "outputs" / "top_keywords.png"

def main() -> None:
    df = pd.read_csv(INPUT_PATH)

    vectorizer = CountVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    matrix = vectorizer.fit_transform(df["clean_definition"])
    terms = vectorizer.get_feature_names_out()
    frequencies = matrix.sum(axis=0).A1

    result = (
        pd.DataFrame({"term": terms, "frequency": frequencies})
        .sort_values("frequency", ascending=False)
        .head(20)
    )

    result.to_csv(KEYWORDS_PATH, index=False)

    plt.figure(figsize=(10, 6))
    plt.barh(result["term"][::-1], result["frequency"][::-1])
    plt.xlabel("Fréquence")
    plt.title("Termes les plus fréquents dans les définitions")
    plt.tight_layout()
    plt.savefig(FIGURE_PATH, dpi=300)

    print(f"Mots-clés sauvegardés : {KEYWORDS_PATH}")
    print(f"Graphique sauvegardé : {FIGURE_PATH}")

if __name__ == "__main__":
    main()
