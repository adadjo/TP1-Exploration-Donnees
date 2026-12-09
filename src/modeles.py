"""Mesures d'évaluation des modèles de régression (TP 2).

Auteur : DADJO AUSPICES MEYER CLEMENT
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluer(y_vrai, y_pred) -> dict:
    """Renvoie MSE, RMSE, MAE et R² (RMSE et MAE sont dans l'unité de la variable cible)."""
    mse = float(mean_squared_error(y_vrai, y_pred))
    return {
        "MSE": mse,
        "RMSE": float(np.sqrt(mse)),
        "MAE": float(mean_absolute_error(y_vrai, y_pred)),
        "R2": float(r2_score(y_vrai, y_pred)),
    }


def tableau(lignes: list[dict]) -> pd.DataFrame:
    """Assemble une liste de dictionnaires (un par modèle) en tableau comparatif."""
    return pd.DataFrame(lignes).set_index("Modèle")
