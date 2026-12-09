"""Rejoue le bloc « finance » du TP 2 de l'énoncé avec plusieurs versions de scikit-learn.

Auteur : DADJO AUSPICES MEYER CLEMENT

Pourquoi : à partir de scikit-learn 1.9, `LinearRegression` utilise son paramètre `tol`
(1e-6 par défaut) comme seuil de coupure numérique sur les données denses. Le code de
l'énoncé donne alors un résultat très différent d'avant (voir notebooks/00_test_du_code_fourni).
Le notebook tourne avec UNE seule version de scikit-learn : ce script mesure les autres.

Comment : pour chaque version demandée, le script crée un environnement virtuel jetable dans un
dossier temporaire, y installe scikit-learn, pandas et numpy, puis exécute le code de l'énoncé
(src/enonce.py) sur les cours d'Apple de data/raw/. Votre installation n'est pas modifiée.

Usage :
    python scripts/comparer_versions_sklearn.py              # compare la version installée et la 1.8.0
    python scripts/comparer_versions_sklearn.py 1.7.2 1.8.0  # versions au choix

Il faut une connexion Internet (téléchargement des paquets) : comptez une à deux minutes par version.
Résultat : resultats/tp2_finance_versions_sklearn.json
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "resultats" / "tp2_finance_versions_sklearn.json"
VERSIONS_PAR_DEFAUT = ["1.8.0"]

# Programme exécuté dans chaque environnement. Il affiche une seule ligne JSON.
PROGRAMME = r'''
import contextlib, io, json, sys
sys.path.insert(0, sys.argv[1])
import numpy, pandas, sklearn
from sklearn.metrics import mean_squared_error, r2_score
from src import donnees, enonce

espace = {"data_finance": donnees.charger_aapl().copy()}
with contextlib.redirect_stdout(io.StringIO()):          # on garde les valeurs, pas les impressions
    enonce.executer(enonce.imports_tp2(), espace)
    enonce.executer(enonce.bloc_finance(), espace)
modele = espace["model_fin"]
print(json.dumps({
    "scikit_learn": sklearn.__version__, "numpy": numpy.__version__, "pandas": pandas.__version__,
    "MSE": float(mean_squared_error(espace["y_test_fin"], espace["predictions_fin"])),
    "R2": float(r2_score(espace["y_test_fin"], espace["predictions_fin"])),
    "coef_Moving_Avg": float(modele.coef_[0]), "coef_Volume": float(modele.coef_[1]),
    "rang_retenu": int(modele.rank_),
}))
'''


def lancer(python: str) -> dict:
    """Exécute PROGRAMME avec l'interpréteur donné et renvoie le dictionnaire de résultats."""
    sortie = subprocess.run([python, "-c", PROGRAMME, str(RACINE)], capture_output=True, text=True, check=True)
    return json.loads(sortie.stdout.strip().splitlines()[-1])


def version_jetable(version: str) -> dict:
    """Crée un environnement virtuel temporaire avec scikit-learn==version et y lance PROGRAMME."""
    with tempfile.TemporaryDirectory(prefix=f"sklearn_{version}_") as dossier:
        venv.create(dossier, with_pip=True)
        python = str(Path(dossier) / ("Scripts" if sys.platform == "win32" else "bin") / "python")
        print(f"  installation de scikit-learn=={version} (pandas, numpy)…", flush=True)
        subprocess.run([python, "-m", "pip", "install", "--quiet", "--disable-pip-version-check",
                        f"scikit-learn=={version}", "pandas", "numpy"], check=True)
        return lancer(python)


def main(versions: list[str]) -> None:
    print("Version installée dans cet environnement…", flush=True)
    resultats = [lancer(sys.executable)]
    for version in versions:
        if version == resultats[0]["scikit_learn"]:
            continue
        print(f"Version {version}", flush=True)
        resultats.append(version_jetable(version))
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps(resultats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n{'scikit-learn':>13} {'MSE':>10} {'R2':>9}  rang")
    for r in resultats:
        print(f"{r['scikit_learn']:>13} {r['MSE']:>10.4f} {r['R2']:>9.6f}  {r['rang_retenu']}")
    print(f"\nRésultats enregistrés : {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main(sys.argv[1:] or VERSIONS_PAR_DEFAUT)
