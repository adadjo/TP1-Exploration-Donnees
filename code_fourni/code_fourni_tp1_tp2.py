# ==============================================================================
# CODE FOURNI DANS L'ÉNONCÉ : recopié tel quel, SANS correction.
# Source : « Modélisation des données (application finance et santé) :
#            TP 1 : Exploration des données », Foad ESMT (campusnumerique.auf.org).
#
# Exécuté tel quel, ce fichier s'arrête à la première lecture de données : les adresses
# (example.com) sont fictives. Les colonnes Age, Visits, Chronic, Medical_Cost (TP 2) et
# Admissions (TP 1) ne figurent pas non plus dans les jeux de données réels de ce dépôt.
# Le test, le diagnostic et les corrections sont dans
# notebooks/00_test_du_code_fourni.ipynb. Tout ce qui suit cet encadré est d'origine.
# ==============================================================================

### TP 1 : Exploration des données

# Import des bibliothèques
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Chargement des données
# Exemple : Données fictives sur les actions boursières
url_finance = 'https://example.com/finance_data.csv' ; # Remplacez par une URL valide ou un chemin local
url_sante = 'https://example.com/sante_data.csv' ; # Remplacez par une URL valide ou un chemin local

data_finance = pd.read_csv(url_finance)
data_sante = pd.read_csv(url_sante)

# 2. Aperçu des données
print("Données Finance :")
print(data_finance.head())
print("\nDonnées Santé :")
print(data_sante.head())

# 3. Statistiques descriptives
print("\nStatistiques descriptives (Finance) :")
print(data_finance.describe())

print("\nStatistiques descriptives (Santé) :")
print(data_sante.describe())

# 4. Nettoyage des données
# Suppression des valeurs manquantes
print("\nNombre de valeurs manquantes avant nettoyage :")
print("Finance:", data_finance.isnull().sum())
print("Santé:", data_sante.isnull().sum())

data_finance = data_finance.dropna()
data_sante = data_sante.dropna()

# 5. Visualisations de base
# Finance : Courbe des prix historiques
plt.figure(figsize=(10, 5))
data_finance['Close'].plot(title='Prix de fermeture des actions', ylabel='Prix ($)')
plt.show()

# Santé : Histogramme des admissions
plt.figure(figsize=(10, 5))
data_sante['Admissions'].hist(bins=20, alpha=0.7)
plt.title("Distribution des admissions hospitalières")
plt.xlabel("Nombre d'admissions")
plt.ylabel("Fréquence")
plt.show()

### TP 2 : Régression linéaire
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Préparation des données
# Finance : Prédiction des prix boursiers
data_finance['Moving_Avg'] = data_finance['Close'].rolling(window=5).mean()
data_finance = data_finance.dropna()
X_fin = data_finance[['Moving_Avg', 'Volume']]
y_fin = data_finance['Close']
X_train_fin, X_test_fin, y_train_fin, y_test_fin = train_test_split(X_fin, y_fin, test_size=0.2, random_state=42)

# Modèle de régression linéaire (Finance)
model_fin = LinearRegression()
model_fin.fit(X_train_fin, y_train_fin)

# Prédictions et évaluation
predictions_fin = model_fin.predict(X_test_fin)
print("\nRésultats Finance:")
print("MSE:", mean_squared_error(y_test_fin, predictions_fin))
print("R^2:", r2_score(y_test_fin, predictions_fin))

# Santé : Prédiction des coûts médicaux
X_sante = data_sante[['Age', 'Visits', 'Chronic']] # Variables explicatives fictives
y_sante = data_sante['Medical_Cost']
X_train_sante, X_test_sante, y_train_sante, y_test_sante = train_test_split(X_sante, y_sante, test_size=0.2, random_state=42)

# Modèle de régression linéaire (Santé)
model_sante = LinearRegression()
model_sante.fit(X_train_sante, y_train_sante)

# Prédictions et évaluation
predictions_sante = model_sante.predict(X_test_sante)
print("\nRésultats Santé:")
print("MSE:", mean_squared_error(y_test_sante, predictions_sante))
print("R^2:", r2_score(y_test_sante, predictions_sante))

# Notes :
# 1. Remplacez les URL ou les noms de colonnes par des valeurs adaptées à vos données réelles.
# 2. Ajoutez des visualisations des résultats (par exemple, courbe réelle vs prédite).
