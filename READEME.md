# Analyse des applications Android (Google Play Store)

Analyse de plus de 9 600 applications du Google Play Store avec Python, puis création d'un dashboard interactif avec Dash.

![Aperçu du dashboard](images/dashboard_preview.png)

## Objectif

Savoir quelles catégories d'applications sont les plus téléchargées, les plus rentables et les moins concurrentielles.

## Données

Source : [Google Play Store Apps sur Kaggle](https://www.kaggle.com/datasets/lava18/google-play-store-apps) (2018).
Le fichier `data/apps_clean.csv` est la version nettoyée par le notebook.

## Ce que j'ai fait

- Nettoyage des données (valeurs manquantes, doublons, conversions de types)
- Analyse par catégorie : téléchargements, nombre d'applications, revenus estimés
- Graphiques : pie chart, donut chart, histogramme, barres, scatterplot
- Dashboard interactif avec un menu pour choisir une application

## Résultats principaux

- `GAME` est la catégorie la plus téléchargée (≈ 13,9 milliards d'installations).
- `COMMUNICATION` a le meilleur ratio installations par application : forte demande, concurrence modérée.
- Seulement 7,8 % des applications sont payantes : le modèle gratuit domine.

## Lancer le projet

```bash
pip install -r requirements.txt
python dashboard/app.py
```

Puis ouvrir http://127.0.0.1:8050 dans le navigateur.

## Contenu du dépôt

```
data/apps_clean.csv                          données nettoyées
notebooks/Analyse_applications_Android.ipynb analyse complète
dashboard/app.py                             dashboard Dash
images/                                      captures d'écran
```

## Technologies

Python, Pandas, Matplotlib, Seaborn, Plotly, Dash