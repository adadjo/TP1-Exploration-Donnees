# TP 1 et TP 2 : exploration des données et régression linéaire (finance et santé)

**Auteur : DADJO AUSPICES MEYER CLEMENT**
Module : *Modélisation des données (application finance et santé)*, ESMT (FOAD)

Ce dépôt contient la résolution complète du **TP 1** (exploration des données) et du **TP 2** (régression linéaire, le « code à tester » de l'énoncé) : cinq notebooks exécutés et commentés, les figures et tableaux qu'ils produisent, et un rapport PDF.

L'énoncé fournit des adresses (`example.com`) et des colonnes (`Admissions`, `Age`, `Visits`, `Chronic`, `Medical_Cost`) fictives. Elles sont remplacées par des **données réelles** : les cours d'Apple, les hospitalisations COVID-19 de six pays (Our World in Data) et un jeu de coûts médicaux individuels, **simulé** (voir la section « Données »).

## Les notebooks

| Notebook | Contenu |
|---|---|
| [`00_test_du_code_fourni`](notebooks/00_test_du_code_fourni.ipynb) | Exécute le code de l'énoncé tel quel, inventorie ce qui ne va pas, le répare au plus juste. |
| [`01_TP1_finance_AAPL`](notebooks/01_TP1_finance_AAPL.ipynb) | Cours d'Apple 2020-2023 : qualité des données, statistiques, moyennes mobiles, rendements et jours extrêmes. |
| [`02_TP1_sante_hospitalisations`](notebooks/02_TP1_sante_hospitalisations.ipynb) | Admissions hebdomadaires dans six pays : format long, valeurs manquantes, histogrammes, boîtes, vagues et anomalies de déclaration. |
| [`03_TP2_regression_finance`](notebooks/03_TP2_regression_finance.ipynb) | Régression de l'énoncé, puis le même problème bien posé : découpage chronologique, référence naïve, validation progressive, rendements. |
| [`04_TP2_regression_sante`](notebooks/04_TP2_regression_sante.ipynb) | Coûts médicaux : cinq modèles, validation croisée, coefficients, diagnostic des erreurs. |

## Résultats principaux

- **Code de l'énoncé.** Exécuté tel quel, il s'arrête à la première ligne de lecture (adresses fictives). Avec de vraies données, le bloc finance donne R² = 0,40 avec scikit-learn 1.9.1, contre 0,9926 avec scikit-learn 1.8.0 et 1.5.2. Depuis la version 1.9, `LinearRegression` applique un seuil numérique (`tol`) qui écarte la moyenne mobile quand le volume (de l'ordre de 10⁸) écrase l'échelle de la variable (de l'ordre de 10²). Standardiser les variables règle le problème.
- **TP 1, finance.** 1 006 séances d'Apple du 2 janvier 2020 au 29 décembre 2023, sans valeur manquante. La clôture passe de 75,09 $ à 192,53 $ (+156,4 %). Volatilité annualisée : 33,6 %. Les rendements ont des queues épaisses : 15 jours « extrêmes », dont 12 en 2020.
- **TP 1, santé.** Les « valeurs aberrantes » de la règle de l'IQR (276 jours, 14 épisodes) sont des sommets de vague épidémique : réels, à conserver. Les vraies anomalies sont 8 jours de déclaration isolés (sept creux autour de jours fériés, un pic en France le 8 février 2023), invisibles sur un diagramme en boîte.
- **TP 2, finance.** Le R² de 0,99 de l'énoncé est un artefact : la moyenne mobile contient le cours à prédire et le tirage aléatoire place chaque jour de test à côté d'un jour d'entraînement. Bien posé (prédire le cours de demain, découpage chronologique), le modèle de l'énoncé se trompe de 3,38 $ (RMSE) contre 2,10 $ pour « demain = aujourd'hui », sur chacune des 5 périodes de test. Le rendement du lendemain n'est pas prévisible : R² = −0,07, sens correct 52,0 % du temps.
- **TP 2, santé.** Avec l'âge, l'IMC et les enfants, R² = 0,155. Avec le tabagisme : 0,781. Avec l'obésité et son interaction avec le tabagisme : 0,873 (0,858 en validation croisée). Le R² varie d'un tirage à l'autre (écart-type de l'ordre de 0,03), donc on rapporte des moyennes. Les données étant simulées, la méthode se transpose, pas les valeurs.

Le détail, les figures et les limites sont dans les notebooks et dans le rapport : [`rapport/Rapport_TP1_TP2_Finance_Sante.pdf`](rapport/Rapport_TP1_TP2_Finance_Sante.pdf).

## Exécuter le projet

Il faut Python 3.10 ou plus récent (testé avec Python 3.13). Les notebooks lisent les données de `data/raw/` : aucune connexion Internet n'est nécessaire.

```bash
# 1. Récupérer le dépôt et se placer à sa racine
git clone <adresse-du-dépôt>
cd TP1-Exploration-Donnees-Finance-Sante

# 2. Créer un environnement Python et installer les dépendances
python -m venv .venv
source .venv/bin/activate          # sous Windows : .venv\Scripts\activate
pip install -r requirements.txt

# 3. Exécuter les cinq notebooks, de 00 à 04 (environ 30 secondes)
python scripts/executer_tout.py

# ... ou les ouvrir un par un
jupyter lab
```

Les figures sont écrites dans `figures/`, les tableaux dans `resultats/` (et `data/processed/`).

Autres scripts :

- `python scripts/telecharger_donnees.py` régénère les instantanés de `data/raw/` (option `--aapl miroir` si Yahoo Finance est inaccessible, `--force` pour écraser les fichiers existants).
- `python scripts/comparer_versions_sklearn.py` rejoue le code de l'énoncé avec une autre version de scikit-learn, dans un environnement virtuel jetable (connexion Internet requise).

## Organisation du dépôt

```
.
├── README.md
├── requirements.txt                    dépendances (bornes basses testées)
├── requirements-versions-testees.txt   versions exactes des résultats du dépôt
├── code_fourni/
│   └── code_fourni_tp1_tp2.py          code de l'énoncé, recopié sans correction
├── data/
│   ├── README.md                       provenance et précautions sur chaque jeu
│   ├── raw/                            instantanés non modifiés (3 fichiers CSV)
│   └── processed/                      données nettoyées, produites par les notebooks
├── notebooks/                          les cinq notebooks, exécutés
├── src/                                fonctions utilisées par les notebooks
│   ├── donnees.py                      chargement et écriture des fichiers
│   ├── enonce.py                       extraction des blocs de code de l'énoncé
│   ├── graphiques.py                   style graphique et formats français
│   └── modeles.py                      métriques (MSE, RMSE, MAE, R²)
├── scripts/
│   ├── telecharger_donnees.py
│   ├── executer_tout.py
│   └── comparer_versions_sklearn.py
├── figures/                            16 graphiques PNG
├── resultats/                          tableaux CSV et fichiers JSON de chiffres
└── rapport/
    └── Rapport_TP1_TP2_Finance_Sante.pdf
```

## Données

| Jeu | Fichier | Source | Remarque |
|---|---|---|---|
| Cours d'Apple (AAPL), 2020-2023 | `data/raw/AAPL_2020-01-01_2023-12-31.csv` | Yahoo Finance (sortie de `yfinance`, `auto_adjust=False`) | `Close` est ajusté des divisions d'actions, pas des dividendes. |
| Hospitalisations COVID-19, 6 pays | `data/raw/owid_covid_hospitalisations_extrait.csv` | Our World in Data (CC BY 4.0) | Format long. Extrait de 6 pays sur 50, sans autre modification. |
| Coûts médicaux individuels | `data/raw/insurance.csv` | B. Lantz, *Machine Learning with R* (aussi sur Kaggle) | **Jeu simulé** : le seul du dépôt qui ne soit pas issu d'observations réelles. |

Précisions importantes, détaillées dans [`data/README.md`](data/README.md) :

- Yahoo Finance n'était pas accessible depuis l'environnement où les instantanés ont été constitués. Les cours d'Apple viennent d'un miroir public de la sortie de `yfinance` (dépôt Pubmarks/datasets), contrôlé sur des clôtures connues. Le téléchargement direct par `yfinance` n'a donc pas pu être essayé. En revanche, `python scripts/telecharger_donnees.py --aapl miroir --force` a été rejoué dans une copie du dépôt : il redonne les trois fichiers de `data/raw/` à l'identique.
- Le jeu de coûts médicaux est présenté par son auteur comme simulé. Il sert à illustrer la méthode de régression, pas à décrire de vrais assurés.

## Reproductibilité et versions

Les résultats chiffrés de ce dépôt ont été produits avec Python 3.13, pandas 3.0.5, numpy 2.5.3, matplotlib 3.11.2, scikit-learn 1.9.1 et scipy 1.18.1 (liste complète dans `requirements-versions-testees.txt`). Les cinq notebooks ont aussi été exécutés avec pandas 2.2.3, numpy 2.1.3, matplotlib 3.9.2, scikit-learn 1.5.2 et scipy 1.14.1 : les tableaux et fichiers de résultats sont identiques (à 10⁻⁶ près), sauf ceux du notebook 00, qui illustre justement un comportement propre à scikit-learn 1.9 et plus récent. Avec une version plus ancienne, ses commentaires (R² = 0,40) ne correspondent plus aux sorties (R² = 0,9926), ce que le notebook signale.

Les découpages aléatoires utilisent `random_state=42`, comme l'énoncé.

## Limites

- Un seul titre (Apple) sur quatre années : les résultats de finance ne se généralisent ni à d'autres actions ni au futur. C'est un exercice pédagogique, pas un conseil de placement.
- Les données d'Our World in Data viennent de déclarations nationales dont les définitions et le rythme varient d'un pays à l'autre ; six pays seulement.
- Les coûts médicaux sont simulés (voir plus haut).
- Les modèles de régression sont linéaires, comme l'énoncé le demande ; d'autres modèles pourraient mieux faire.

Usage pédagogique. Les jeux de données restent soumis aux licences de leurs sources (voir `data/README.md`).
