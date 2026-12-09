"""Style graphique commun aux notebooks du dépôt.

Auteur : DADJO AUSPICES MEYER CLEMENT

Principes appliqués :
- une palette de couleurs distinguables, y compris par les personnes daltoniennes ;
- un quadrillage discret et des marques fines ;
- chaque courbe est identifiée par une légende (et, si possible, une étiquette directe),
  jamais par la couleur seule ;
- tous les textes sont en français (virgule décimale, espace insécable entre milliers).
"""

from __future__ import annotations

import math
from datetime import datetime
from pathlib import Path

import matplotlib as mpl
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from cycler import cycler
from matplotlib.ticker import FuncFormatter

RACINE = Path(__file__).resolve().parents[1]
DOSSIER_FIGURES = RACINE / "figures"

# Palette catégorielle, dans l'ordre d'attribution.
BLEU, ORANGE, TURQUOISE, JAUNE = "#257de0", "#f47230", "#00b894", "#f2a600"
MAGENTA, VERT, VIOLET, ROUGE = "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"
SERIES = [BLEU, ORANGE, TURQUOISE, JAUNE, MAGENTA, VERT, VIOLET, ROUGE]

# Encres et fonds.
ENCRE, ENCRE_2 = "#191919", "#666666"
GRILLE, AXE, FOND = "#e7e7e7", "#c2c2c2", "#ffffff"
GRIS_NEUTRE = "#efefef"

MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
        "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def appliquer_style() -> None:
    """Applique le style commun à tous les graphiques matplotlib du notebook."""
    mpl.rcParams.update({
        "figure.figsize": (7.2, 3.9),
        "figure.dpi": 110,
        "figure.facecolor": FOND,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "savefig.facecolor": FOND,
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "text.color": ENCRE,
        "axes.facecolor": FOND,
        "axes.edgecolor": AXE,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "grid.color": GRILLE,
        "grid.linewidth": 0.8,
        "grid.linestyle": "-",
        "axes.titlelocation": "left",
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.titlepad": 10,
        "axes.labelcolor": ENCRE_2,
        "axes.labelsize": 9,
        "axes.unicode_minus": True,
        "xtick.color": ENCRE_2,
        "ytick.color": ENCRE_2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.frameon": False,
        "legend.fontsize": 8.5,
        "legend.labelcolor": ENCRE_2,
        "lines.linewidth": 1.5,
        "lines.solid_capstyle": "round",
        "patch.edgecolor": FOND,
        "patch.linewidth": 0.8,
        "axes.prop_cycle": cycler(color=SERIES),
    })


# ---------------------------------------------------------------- formats français

def nombre_fr(valeur: float, decimales: int = 0) -> str:
    """Formate un nombre à la française : 12 345,67 (espace insécable, virgule décimale)."""
    texte = f"{valeur:,.{decimales}f}".replace(",", " ").replace(".", ",")
    return texte.replace("-", "−")


def pct_fr(valeur: float, decimales: int = 1, signe: bool = False) -> str:
    """Formate une proportion en pourcentage à la française : 0,156 -> « 15,6 % » (espace insécable)."""
    texte = nombre_fr(abs(valeur) * 100, decimales)
    prefixe = "−" if valeur < 0 else ("+" if signe else "")
    return f"{prefixe}{texte}\u00a0%"


def formateur(decimales: int = 0, suffixe: str = "") -> FuncFormatter:
    """Formateur d'axe : nombres à la française, avec un suffixe éventuel (« % », « $ »...)."""
    return FuncFormatter(lambda v, _pos: nombre_fr(v, decimales) + suffixe)


_EXPOSANTS = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def puissance_dix_fr(exposant: int) -> str:
    """6 -> « 10⁶ », -7 -> « 10⁻⁷ »."""
    return "10" + str(int(exposant)).translate(_EXPOSANTS)


def sci_fr(valeur: float, chiffres: int = 1) -> str:
    """Notation scientifique à la française : 4.5e-7 -> « 4,5 × 10⁻⁷ » (espaces insécables)."""
    if valeur == 0:
        return "0"
    exposant = math.floor(math.log10(abs(valeur)))
    mantisse = round(valeur / 10 ** exposant, chiffres)
    if abs(mantisse) >= 10:                       # 9,96 arrondi à 10,0 : on passe à la puissance suivante
        mantisse, exposant = mantisse / 10, exposant + 1
    return f"{nombre_fr(mantisse, chiffres)}\u00a0×\u00a0{puissance_dix_fr(exposant)}"


def date_fr(date, avec_annee: bool = True) -> str:
    """12 mars 2020 -> « 12 mars 2020 » (mois abrégé en français)."""
    d = date.to_pydatetime() if hasattr(date, "to_pydatetime") else date
    jour = "1er" if d.day == 1 else str(d.day)
    texte = f"{jour} {MOIS[d.month - 1]}"
    return f"{texte} {d.year}" if avec_annee else texte


def axe_annees(ax, debut=None, fin=None) -> None:
    """Axe des dates : un repère par 1er janvier. `debut` et `fin` (années) fixent les bornes."""
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    if debut is not None and fin is not None:
        ax.set_xlim(datetime(debut, 1, 1), datetime(fin, 1, 1))


def axe_mois(ax, pas: int = 1, avec_annee: bool = True) -> None:
    """Axe des dates : un repère tous les `pas` mois (à partir de janvier), libellés en français."""
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=range(1, 13, pas)))

    def _libelle(valeur, _pos):
        d = mdates.num2date(valeur)
        return f"{MOIS[d.month - 1]} {d.year}" if avec_annee else MOIS[d.month - 1]

    ax.xaxis.set_major_formatter(FuncFormatter(_libelle))


def axe_lundis(ax, pas: int = 1) -> None:
    """Axe des dates : un repère tous les `pas` lundis, libellé « 18 avr. »."""
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=pas))

    def _libelle(valeur, _pos):
        d = mdates.num2date(valeur)
        return f"{d.day} {MOIS[d.month - 1]}"

    ax.xaxis.set_major_formatter(FuncFormatter(_libelle))


# ---------------------------------------------------------------- annotations

def etiquette_fin(ax, x, y, texte: str, couleur: str, dx: float = 6, dy: float = 0) -> None:
    """Étiquette directe à l'extrémité d'une courbe : pastille de la couleur + texte gris."""
    ax.plot([x], [y], linestyle="none", marker="o", markersize=4.5, color=couleur,
            markeredgecolor=FOND, markeredgewidth=1.2, zorder=6, clip_on=False)
    ax.annotate(texte, (x, y), xytext=(dx + 3, dy), textcoords="offset points",
                va="center", ha="left", color=ENCRE_2, fontsize=8.5, annotation_clip=False)


def annoter(ax, x, y, texte: str, dx: float = 0, dy: float = 14, ha: str = "center",
            couleur_point: str | None = None) -> None:
    """Repère sélectif : point (facultatif) + texte relié par un trait fin."""
    if couleur_point:
        ax.plot([x], [y], linestyle="none", marker="o", markersize=5, color=couleur_point,
                markeredgecolor=FOND, markeredgewidth=1.2, zorder=6)
    ax.annotate(texte, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha,
                va="bottom" if dy >= 0 else "top", color=ENCRE_2, fontsize=8.5,
                arrowprops={"arrowstyle": "-", "color": AXE, "linewidth": 0.8,
                            "shrinkA": 0, "shrinkB": 2})


def sous_titre(ax, texte: str) -> None:
    """Sous-titre en encre secondaire, juste sous le titre (à gauche)."""
    ax.text(0, 1.015, texte, transform=ax.transAxes, ha="left", va="bottom",
            color=ENCRE_2, fontsize=8.5)


def titre(ax, texte: str, sous_texte: str | None = None, lettre: str | None = None,
          taille: float | None = None) -> None:
    """Titre à gauche (avec « (a) » en tête si `lettre` est donnée) et sous-titre éventuel."""
    if lettre:
        texte = f"({lettre}) {texte}"
    ax.set_title(texte, pad=19 if sous_texte else 10, fontsize=taille or mpl.rcParams["axes.titlesize"])
    if sous_texte:
        sous_titre(ax, sous_texte)


def lettre_panneau(ax, lettre: str) -> None:
    """Lettre (a), (b)... en haut à gauche d'un panneau."""
    ax.text(-0.02, 1.13, f"({lettre})", transform=ax.transAxes, ha="right", va="bottom",
            color=ENCRE_2, fontsize=9, fontweight="bold")


# ---------------------------------------------------------------- sauvegarde

def sauver(fig, nom: str) -> Path:
    """Enregistre la figure en PNG (200 ppp) dans figures/ et renvoie le chemin."""
    DOSSIER_FIGURES.mkdir(parents=True, exist_ok=True)
    chemin = DOSSIER_FIGURES / f"{nom}.png"
    fig.savefig(chemin)
    print(f"Figure enregistrée : figures/{chemin.name}")
    return chemin
