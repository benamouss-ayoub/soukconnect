"""L'arbre des catégories du catalogue (pattern Composite)."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit

SEPARATEUR = " › "


class Categorie:
    """Un nœud de l'arbre : des sous-catégories et des produits."""

    def __init__(self, nom: str):
        if not nom.strip():
            raise ValueError("Le nom de la catégorie est obligatoire")

        self.nom = nom.strip()
        self._parent: Categorie | None = None
        self._enfants: list[Categorie] = []
        self._produits: list[Produit] = []

    # Construction
    def ajouter_sous_categorie(self, nom: str) -> Categorie:
        if any(enfant.nom == nom for enfant in self._enfants):
            raise ValueError(f"« {nom} » existe déjà sous « {self.nom} »")

        enfant = Categorie(nom)
        enfant._parent = self
        self._enfants.append(enfant)
        return enfant

    def ajouter_produit(self, produit: Produit) -> None:
        self._produits.append(produit)

    @property
    def parent(self) -> Categorie | None:
        return self._parent

    @property
    def enfants(self) -> tuple[Categorie, ...]:
        return tuple(self._enfants)

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits)

    # Nombre de produits
    def nombre_produits(self) -> int:
        return len(self._produits) + sum(enfant.nombre_produits() for enfant in self._enfants)

    # Remonter vers la racine
    def profondeur(self) -> int:
        niveau, noeud = 0, self

        while noeud._parent is not None:
            niveau, noeud = niveau + 1, noeud._parent

        return niveau

    def chemin(self) -> str:
        noms, noeud = [], self

        while noeud is not None:
            noms.append(noeud.nom)
            noeud = noeud._parent

        return SEPARATEUR.join(reversed(noms))

    # Parcours et recherche
    def valeur_stock(self) -> Decimal:
        valeur_locale = sum(
            (produit.valeur_stock() for produit in self._produits),
            Decimal("0"),
        )
        valeur_enfants = sum(
            (enfant.valeur_stock() for enfant in self._enfants),
            Decimal("0"),
        )
        return valeur_locale + valeur_enfants

    def tous_les_produits(self) -> list[Produit]:
        resultat = list(self._produits)

        for enfant in self._enfants:
            resultat.extend(enfant.tous_les_produits())

        return resultat

    def trouver(self, nom: str) -> Categorie | None:
        if self.nom == nom:
            return self

        for enfant in self._enfants:
            resultat = enfant.trouver(nom)
            if resultat is not None:
                return resultat

        return None

    def hauteur(self) -> int:
        if not self._enfants:
            return 0

        return 1 + max(enfant.hauteur() for enfant in self._enfants)

    # Parcours en largeur
    def parcours_largeur(self) -> list[str]:
        resultat = []
        file = deque([self])

        while file:
            noeud = file.popleft()
            resultat.append(noeud.nom)
            file.extend(noeud._enfants)

        return resultat

    # Affichage
    def afficher(self, niveau: int = 0) -> str:
        lignes = []

        def parcourir(categorie: Categorie, profondeur: int) -> None:
            indentation = "  " * profondeur
            lignes.append(f"{indentation}{categorie.nom} ({categorie.nombre_produits()})")

            for enfant in categorie._enfants:
                parcourir(enfant, profondeur + 1)

        parcourir(self, niveau)
        return "\n".join(lignes)
