"""Fonctions utilitaires partagées par tout le projet."""

import re
import unicodedata
from decimal import ROUND_HALF_UP, Decimal

CENTIME = Decimal("0.01")


def arrondir(montant: Decimal) -> Decimal:
    """Arrondit un montant au centime, à la manière d'une caisse."""
    return montant.quantize(CENTIME, rounding=ROUND_HALF_UP)


def formater_prix(montant: Decimal) -> str:
    """Affiche un montant en dirhams."""
    texte = f"{arrondir(montant):,.2f}"
    texte = texte.replace(",", " ").replace(".", ",")
    return f"{texte} DH"


def sans_accents(texte: str) -> str:
    """Supprime les accents d'un texte."""
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


def mots_normalises(texte: str) -> list[str]:
    """Transforme un texte en mots minuscules sans accents."""
    return re.findall(r"[a-z0-9]+", sans_accents(texte).lower())
