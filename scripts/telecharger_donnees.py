"""Télécharge (ou régénère) les instantanés de données du dossier data/raw.

Auteur : DADJO AUSPICES MEYER CLEMENT
Module : Modélisation des données (application finance et santé) - ESMT (FOAD)

Usage (depuis la racine du dépôt) :
    python scripts/telecharger_donnees.py              # AAPL via yfinance (par défaut)
    python scripts/telecharger_donnees.py --aapl miroir  # AAPL via le miroir GitHub (sans API Yahoo)
    python scripts/telecharger_donnees.py --force        # écrase les fichiers existants

Sources :
    - AAPL  : Yahoo Finance, bibliothèque yfinance (auto_adjust=False).
              Miroir : dépôt public Pubmarks/datasets (fichiers annuels produits avec
              yfinance, auto_adjust=False, prix arrondis à 3 décimales).
    - Santé : Our World in Data, COVID-19 hospitalizations (licence CC BY 4.0).
    - Coûts : Medical Cost Personal Dataset (insurance.csv), B. Lantz,
              « Machine Learning with R » ; aussi publié sur Kaggle.
"""

from __future__ import annotations

import argparse
import io
import sys
import urllib.request
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
DOSSIER_RAW = RACINE / "data" / "raw"

TICKER, DEBUT, FIN = "AAPL", "2020-01-01", "2023-12-31"
FICHIER_AAPL = DOSSIER_RAW / f"{TICKER}_{DEBUT}_{FIN}.csv"

URL_OWID = ("https://raw.githubusercontent.com/owid/covid-19-data/master/"
            "public/data/hospitalizations/covid-hospitalizations.csv")
PAYS_OWID = ["France", "Belgium", "Germany", "Italy", "Spain", "Switzerland"]
FICHIER_OWID = DOSSIER_RAW / "owid_covid_hospitalisations_extrait.csv"

URL_COUTS = ("https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/"
             "master/insurance.csv")
FICHIER_COUTS = DOSSIER_RAW / "insurance.csv"

URL_MIROIR_AAPL = ("https://raw.githubusercontent.com/Pubmarks/datasets/main/"
                   "data/stocks/AAPL/{annee}/ohlcv.csv")


def lire_url(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as reponse:
        return reponse.read()


def aapl_yfinance() -> pd.DataFrame:
    """Cours quotidiens via yfinance, au même format que l'instantané versionné."""
    import yfinance as yf

    # auto_adjust=False : « Close » = clôture ajustée des splits mais pas des dividendes,
    # valeur stable dans le temps (contrairement à « Adj Close », recalculée à chaque dividende).
    brut = yf.download(TICKER, start=DEBUT, end=FIN, auto_adjust=False, multi_level_index=False, progress=False)
    if brut is None or brut.empty:
        raise RuntimeError("yfinance n'a renvoyé aucune donnée (connexion à Yahoo Finance ?)")
    if isinstance(brut.columns, pd.MultiIndex):  # précaution : colonnes (Price, Ticker) si l'option est ignorée
        brut.columns = brut.columns.get_level_values(0)
    brut = brut.reset_index()
    colonnes = ["Date", "Open", "High", "Low", "Close", "Volume"]
    if "Adj Close" in brut.columns:
        colonnes.insert(5, "Adj Close")
    brut["Date"] = pd.to_datetime(brut["Date"]).dt.strftime("%Y-%m-%d")
    return brut[colonnes]


def aapl_miroir() -> pd.DataFrame:
    """Mêmes données (sortie yfinance) depuis le miroir GitHub, utile si Yahoo est inaccessible."""
    morceaux = []
    for annee in range(int(DEBUT[:4]), int(FIN[:4]) + 1):
        texte = lire_url(URL_MIROIR_AAPL.format(annee=annee))
        morceaux.append(pd.read_csv(io.BytesIO(texte), dtype=str))
    df = pd.concat(morceaux, ignore_index=True)
    df = df.rename(columns={"date": "Date", "open": "Open", "high": "High",
                            "low": "Low", "close": "Close", "volume": "Volume"})
    return df[(df["Date"] >= DEBUT) & (df["Date"] < FIN)]


def owid_extrait() -> pd.DataFrame:
    complet = pd.read_csv(io.BytesIO(lire_url(URL_OWID)), dtype={"value": str})
    return complet[complet["entity"].isin(PAYS_OWID)]


def couts_medicaux() -> bytes:
    # Fichier recopié tel quel (octet pour octet) : aucune transformation à ce stade.
    return lire_url(URL_COUTS)


def enregistrer(donnees: pd.DataFrame | bytes, chemin: Path, force: bool) -> None:
    if chemin.exists() and not force:
        print(f"[conservé] {chemin.relative_to(RACINE)} existe déjà (utiliser --force pour écraser)")
        return
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(donnees, bytes):
        chemin.write_bytes(donnees)
        lignes = donnees.count(b"\n")
    else:
        donnees.to_csv(chemin, index=False)
        lignes = len(donnees)
    print(f"[écrit]    {chemin.relative_to(RACINE)} : {lignes} lignes")


def main() -> int:
    parseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parseur.add_argument("--aapl", choices=["yfinance", "miroir"], default="yfinance",
                         help="source des cours AAPL (défaut : yfinance)")
    parseur.add_argument("--force", action="store_true", help="écraser les fichiers existants")
    args = parseur.parse_args()

    taches = [
        (FICHIER_AAPL, aapl_yfinance if args.aapl == "yfinance" else aapl_miroir),
        (FICHIER_OWID, owid_extrait),
        (FICHIER_COUTS, couts_medicaux),
    ]
    erreurs = 0
    for chemin, fonction in taches:
        if chemin.exists() and not args.force:
            print(f"[conservé] {chemin.relative_to(RACINE)} existe déjà (utiliser --force pour écraser)")
            continue
        try:
            enregistrer(fonction(), chemin, force=True)
        except Exception as exc:  # on continue avec les autres jeux de données
            erreurs += 1
            print(f"[échec]    {chemin.name} : {type(exc).__name__}: {exc}", file=sys.stderr)
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
