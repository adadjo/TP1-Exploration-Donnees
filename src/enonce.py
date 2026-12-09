"""Accès au code de l'énoncé (`code_fourni/code_fourni_tp1_tp2.py`), sans le modifier.

Auteur : DADJO AUSPICES MEYER CLEMENT

Le fichier de l'énoncé est lu tel quel ; ce module en découpe seulement des blocs
(imports du TP 2, bloc finance, bloc santé) pour pouvoir les exécuter séparément,
avec d'autres données, dans le notebook 00 et dans `scripts/comparer_versions_sklearn.py`.
"""

from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
FICHIER = RACINE / "code_fourni" / "code_fourni_tp1_tp2.py"

# Repères présents une seule fois dans le fichier de l'énoncé.
DEBUT_TP2 = "### TP 2 : Régression linéaire"
DEBUT_FINANCE = "# Préparation des données"
DEBUT_SANTE = "# Santé : Prédiction des coûts médicaux"
FIN = "# Notes :"


def source() -> str:
    """Le fichier complet (en-tête de ce dépôt compris)."""
    return FICHIER.read_text(encoding="utf-8")


def _entre(debut: str, fin: str) -> str:
    texte = source()
    for repere in (debut, fin):
        if texte.count(repere) != 1:
            raise ValueError(f"Repère introuvable ou répété dans {FICHIER.name} : {repere!r}")
    return texte[texte.index(debut):texte.index(fin)].rstrip() + "\n"


def imports_tp2() -> str:
    """Les trois lignes `from sklearn... import ...` du TP 2."""
    return _entre(DEBUT_TP2, DEBUT_FINANCE)


def bloc_finance() -> str:
    """TP 2, partie finance : moyenne mobile, découpage, régression, MSE et R²."""
    return _entre(DEBUT_FINANCE, DEBUT_SANTE)


def bloc_sante() -> str:
    """TP 2, partie santé : régression sur Age, Visits, Chronic."""
    return _entre(DEBUT_SANTE, FIN)


def executer(code: str, espace: dict | None = None) -> dict:
    """Exécute un bloc dans `espace` (un dictionnaire de variables) et renvoie cet espace."""
    espace = {} if espace is None else espace
    exec(compile(code, "<code de l'énoncé>", "exec"), espace)
    return espace
