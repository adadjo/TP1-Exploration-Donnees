# Données

Les fichiers de `raw/` sont des **instantanés versionnés**. Ils rendent les notebooks reproductibles même sans connexion. On peut les régénérer avec `python scripts/telecharger_donnees.py`. Les fichiers de `processed/` sont produits par les notebooks.

## `raw/` : données brutes (non modifiées)

| Fichier | Contenu | Source | Taille |
|---|---|---|---|
| `AAPL_2020-01-01_2023-12-31.csv` | Cours quotidiens d'Apple (Date, Open, High, Low, Close, Volume) | Yahoo Finance, via `yfinance` (`auto_adjust=False`) | 1 006 séances |
| `owid_covid_hospitalisations_extrait.csv` | Hospitalisations COVID-19, format long (entity, iso_code, date, indicator, value), 8 indicateurs | Our World in Data, licence CC BY 4.0 | 49 348 lignes, 6 pays |
| `insurance.csv` | Medical Cost Personal Dataset (age, sex, bmi, children, smoker, region, charges) | B. Lantz, *Machine Learning with R* (également publié sur Kaggle) | 1 338 assurés |

### Précisions sur la provenance

- **AAPL.** Les prix sont ajustés des divisions d'actions (split 4:1 du 31/08/2020) mais pas des dividendes : c'est la colonne `Close` renvoyée par `yf.download(..., auto_adjust=False)`. Yahoo Finance n'était pas accessible depuis l'environnement où l'instantané a été constitué. Celui-ci a donc été assemblé à partir du miroir public [Pubmarks/datasets](https://github.com/Pubmarks/datasets) (`data/stocks/AAPL/<année>/ohlcv.csv`). Ces fichiers sont produits par `yf.download(..., auto_adjust=False)`, avec des prix arrondis à 3 décimales. Contrôles effectués sur des clôtures connues : 75,09 $ le 02/01/2020, 132,69 $ le 31/12/2020, 182,01 $ le 03/01/2022 et 192,53 $ le 29/12/2023. Le nombre de séances correspond au calendrier du NYSE (253 + 252 + 251 + 250). Pour retélécharger directement depuis Yahoo : `python scripts/telecharger_donnees.py --force`. Il peut alors apparaître une colonne `Adj Close` en plus, ainsi que des écarts d'arrondi à la 4e décimale.
- **OWID.** Le fichier d'origine compte 50 pays. L'extrait conserve la France, la Belgique, l'Allemagne, l'Italie, l'Espagne et la Suisse, sans aucune autre modification. URL : `https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/hospitalizations/covid-hospitalizations.csv`.
- **Coûts médicaux.** Le fichier est copié tel quel depuis `https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv`. Il est identique au jeu Kaggle « Medical Cost Personal Datasets ». **Attention : ce jeu est simulé.** Son auteur le présente comme « a simulated dataset » ([Lantz, *Machine Learning with R*, chap. 6](https://www.packtpub.com/en-SI/product/machine-learning-with-r-9781782162148/chapter/forecasting-numeric-data-regression-methods-6/section/example-predicting-medical-expenses-using-linear-regression-ch06lvl1sec33)), et la documentation du paquet R `liver` précise qu'il est « simulated on the basis of demographic statistics from the US Census Bureau ». Il sert ici à illustrer la méthode de régression, pas à décrire de vrais assurés. C'est le seul jeu du dépôt qui ne soit pas issu d'observations réelles. Il a été retenu parce que le TP 2 demande de prédire un coût médical individuel, ce que les données agrégées d'Our World in Data ne permettent pas.

Usage strictement pédagogique.
