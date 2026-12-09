"""Exécute les notebooks du dépôt, dans l'ordre, et enregistre leurs sorties.

Auteur : DADJO AUSPICES MEYER CLEMENT

Chaque notebook est exécuté depuis le dossier `notebooks/` ; il enregistre ses figures dans
`figures/` et ses tableaux dans `resultats/` (et `data/processed/`). Les sorties affichées sont
réécrites dans le fichier .ipynb.

Usage (depuis la racine du dépôt) :
    python scripts/executer_tout.py          # les cinq notebooks, de 00 à 04
    python scripts/executer_tout.py 03 04    # seulement certains notebooks, par leur numéro

Il faut les paquets de requirements.txt (en particulier nbclient et ipykernel).
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

RACINE = Path(__file__).resolve().parents[1]
DOSSIER = RACINE / "notebooks"


def notebooks_a_executer(numeros: list[str]) -> list[Path]:
    tous = sorted(DOSSIER.glob("[0-9][0-9]_*.ipynb"))
    if not numeros:
        return tous
    choisis = [n for n in tous if n.name[:2] in numeros]
    inconnus = sorted(set(numeros) - {n.name[:2] for n in choisis})
    if inconnus:
        raise SystemExit(f"Notebook(s) introuvable(s) : {', '.join(inconnus)}")
    return choisis


def executer(chemin: Path) -> float:
    """Exécute un notebook et le réécrit avec ses sorties. Renvoie la durée en secondes."""
    notebook = nbformat.read(chemin, as_version=4)
    client = NotebookClient(notebook, timeout=900, kernel_name="python3",
                            resources={"metadata": {"path": str(DOSSIER)}})
    debut = time.time()
    client.execute()
    nbformat.write(notebook, chemin)
    return time.time() - debut


def main(numeros: list[str]) -> None:
    for chemin in notebooks_a_executer(numeros):
        print(f"{chemin.name} … ", end="", flush=True)
        try:
            duree = executer(chemin)
        except CellExecutionError as erreur:
            print("ÉCHEC")
            print(str(erreur)[:3000])
            raise SystemExit(1)
        print(f"ok ({duree:.0f} s)")


if __name__ == "__main__":
    main(sys.argv[1:])
