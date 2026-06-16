# -volution-s-mantique-des-d-finitions-de-la-d-gradation-des-terres
Projet TAL réalisé avec le CNRS portant sur l'analyse sémantique et l'évolution terminologique des définitions de la dégradation des terres dans des corpus spécialisés.
# Évolution sémantique des définitions de la dégradation des terres

## Présentation du projet

Ce projet a été réalisé dans le cadre d'un travail universitaire en collaboration avec le CNRS.

L'objectif est d'étudier l'évolution des définitions de la dégradation des terres à travers différents corpus scientifiques et institutionnels. L'analyse porte sur les variations lexicales, sémantiques et terminologiques observées dans les définitions publiées au fil du temps.

## Objectifs

- Collecter et comparer des définitions de la dégradation des terres issues de différentes sources.
- Identifier les variations terminologiques entre les définitions.
- Étudier les évolutions sémantiques du concept au fil du temps.
- Analyser les structures linguistiques présentes dans les définitions.
- Visualiser les similitudes et les différences entre les définitions.

## Méthodologie

1. Nettoyage et normalisation des définitions.
2. Extraction des mots-clés et des n-grammes.
3. Analyse de fréquence des termes.
4. Calcul de similarité entre définitions avec TF-IDF et similarité cosinus.
5. Clustering hiérarchique des définitions.
6. Visualisation des résultats sous forme de graphiques et de heatmap.

## Technologies utilisées

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- NLP / TAL
- Analyse de corpus
- Analyse sémantique
- Visualisation de données

## Structure du projet

```text
land_degradation_definition_analysis/
├── data/
│   └── land_degradation_definitions_sample.csv
├── src/
│   ├── 01_preprocess.py
│   ├── 02_keyword_analysis.py
│   ├── 03_similarity_analysis.py
│   └── 04_clustering_visualization.py
├── outputs/
├── requirements.txt
└── README.md
```

## Exécution

```bash
pip install -r requirements.txt

python src/01_preprocess.py
python src/02_keyword_analysis.py
python src/03_similarity_analysis.py
python src/04_clustering_visualization.py
```

## Résultats attendus

Le projet génère un corpus nettoyé, un tableau des mots-clés, une matrice de similarité, une heatmap et un dendrogramme.

## Auteur

Xin Cui  
Master Langue et Informatique — TAL / NLP  
Sorbonne Université
