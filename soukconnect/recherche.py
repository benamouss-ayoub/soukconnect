"""Index inversé pour la recherche de produits par mots-clés."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit


class IndexTexte:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}
        self._termes_par_sku: dict[str, set[str]] = {}

    def indexer(self, produit: Produit) -> None:
        """Ajoute un produit dans l'index inversé."""

        sku = produit.sku

        # Supprimer les anciens termes si le produit est réindexé.
        anciens_termes = self._termes_par_sku.get(sku, set())

        for terme in anciens_termes:
            self._index[terme].discard(sku)

            if not self._index[terme]:
                del self._index[terme]

        # Construire le texte à indexer.
        cooperative = produit.cooperative.nom if produit.cooperative else ""

        texte = f"{produit.sku} {produit.nom} {cooperative}"
        termes = set(mots_normalises(texte))

        self._produits[sku] = produit
        self._termes_par_sku[sku] = termes

        for terme in termes:
            self._index.setdefault(terme, set()).add(sku)

    def rechercher(self, texte: str) -> list[Produit]:
        """Retourne les produits contenant tous les mots recherchés."""

        termes = set(mots_normalises(texte))

        if not termes:
            return []

        correspondances = None

        for terme in termes:
            produits = self._index.get(terme, set())

            if correspondances is None:
                correspondances = produits.copy()
            else:
                correspondances.intersection_update(produits)

            if not correspondances:
                return []

        return [produit for sku, produit in self._produits.items() if sku in correspondances]
