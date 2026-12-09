"""Chargement des jeux de données du dépôt (instantanés de `data/raw/`).

Auteur : DADJO AUSPICES MEYER CLEMENT

Les notebooks 01 et 02 détaillent pas à pas le nettoyage ; les autres notebooks
utilisent ces fonctions pour partir tous du même point de départ.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
DOSSIER_BRUT = RACINE / "data" / "raw"

FICHIER_AAPL = DOSSIER_BRUT / "AAPL_2020-01-01_2023-12-31.csv"
FICHIER_OWID = DOSSIER_BRUT / "owid_covid_hospitalisations_extrait.csv"
FICHIER_ASSURANCE = DOSSIER_BRUT / "insurance.csv"

COLONNES_COURS = ["Open", "High", "Low", "Close", "Volume"]


def charger_aapl() -> pd.DataFrame:
    """Cours quotidiens d'Apple : index = dates (triées, sans doublon), colonnes numériques."""
    brut = pd.read_csv(FICHIER_AAPL)
    brut["Date"] = pd.to_datetime(brut["Date"], format="%Y-%m-%d")
    cours = brut.sort_values("Date").drop_duplicates("Date", keep="last").set_index("Date")
    for colonne in COLONNES_COURS:
        cours[colonne] = pd.to_numeric(cours[colonne], errors="coerce")
    return cours


def charger_owid() -> pd.DataFrame:
    """Hospitalisations COVID-19 (Our World in Data), format long, dates converties."""
    donnees = pd.read_csv(FICHIER_OWID)
    donnees["date"] = pd.to_datetime(donnees["date"], format="%Y-%m-%d")
    return donnees


def charger_assurance() -> pd.DataFrame:
    """Coûts médicaux individuels (jeu simulé de B. Lantz), tel quel."""
    return pd.read_csv(FICHIER_ASSURANCE)


# ---------------------------------------------------------------- sorties

DOSSIER_RESULTATS = RACINE / "resultats"
DOSSIER_TRAITE = RACINE / "data" / "processed"


def _en_python(valeur):
    """Convertit les types numpy / pandas en types JSON (float, int, str, liste, dict)."""
    import numpy as np

    if isinstance(valeur, np.ndarray):
        return _en_python(valeur.tolist())
    if isinstance(valeur, dict):
        return {str(cle): _en_python(v) for cle, v in valeur.items()}
    if isinstance(valeur, (list, tuple)):
        return [_en_python(v) for v in valeur]
    if isinstance(valeur, (np.integer,)):
        return int(valeur)
    if isinstance(valeur, (np.floating,)):
        return None if np.isnan(valeur) else float(valeur)
    if isinstance(valeur, float):
        return None if valeur != valeur else valeur
    if isinstance(valeur, (pd.Timestamp,)):
        return valeur.strftime("%Y-%m-%d")
    if isinstance(valeur, (np.bool_,)):
        return bool(valeur)
    return valeur


def ecrire_json(nom: str, contenu: dict) -> Path:
    """Écrit `resultats/<nom>.json` (UTF-8, indenté) et renvoie le chemin."""
    import json

    DOSSIER_RESULTATS.mkdir(parents=True, exist_ok=True)
    chemin = DOSSIER_RESULTATS / f"{nom}.json"
    chemin.write_text(json.dumps(_en_python(contenu), ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(f"Résultats enregistrés : resultats/{chemin.name}")
    return chemin


def ecrire_csv(donnees_a_ecrire: pd.DataFrame, nom: str, dossier: Path | None = None, **options) -> Path:
    """Écrit un tableau en CSV UTF-8 (par défaut dans `resultats/`) et renvoie le chemin."""
    dossier = dossier or DOSSIER_RESULTATS
    dossier.mkdir(parents=True, exist_ok=True)
    chemin = dossier / nom
    donnees_a_ecrire.to_csv(chemin, encoding="utf-8", **options)
    print(f"Fichier enregistré : {chemin.relative_to(RACINE)}")
    return chemin
