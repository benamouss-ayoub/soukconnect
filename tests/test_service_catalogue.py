from decimal import Decimal

import pytest

from soukconnect.catalogue import Catalogue
from soukconnect.categories import Categorie
from soukconnect.produit import ProduitEnStock
from soukconnect.service_catalogue import ServiceCatalogue


@pytest.fixture
def service_catalogue() -> ServiceCatalogue:
    """Prépare un catalogue avec trois produits et deux catégories."""

    # 1. Créer les catégories
    racine = Categorie("Catalogue")

    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    huiles = argan.ajouter_sous_categorie("Huiles")

    decoration = racine.ajouter_sous_categorie("Decoration")
    poterie = decoration.ajouter_sous_categorie("Poterie")

    # 2. Créer les produits
    huile_250 = ProduitEnStock(
        "ARG-250",
        "Huile d'argan 250 ml",
        Decimal("149.90"),
        10,
    )

    huile_500 = ProduitEnStock(
        "ARG-500",
        "Huile d'argan 500 ml",
        Decimal("269.00"),
        4,
    )

    tajine = ProduitEnStock(
        "POT-12",
        "Tajine de Safi",
        Decimal("220.00"),
        5,
    )

    # 3. Remplir le catalogue principal
    catalogue = Catalogue()

    for produit in [huile_250, huile_500, tajine]:
        catalogue.ajouter(produit)

    # 4. Associer les produits aux catégories
    huiles.ajouter_produit(huile_250)
    huiles.ajouter_produit(huile_500)
    poterie.ajouter_produit(tajine)

    # 5. Créer le service
    return ServiceCatalogue(catalogue, racine)


def test_recherche_par_texte(service_catalogue):
    resultats = service_catalogue.rechercher(texte="argan")

    assert [p.sku for p in resultats] == ["ARG-250", "ARG-500"]


def test_recherche_par_categorie(service_catalogue):
    resultats = service_catalogue.rechercher(categorie="Huiles")

    assert [p.sku for p in resultats] == ["ARG-250", "ARG-500"]


def test_recherche_par_categorie_inexistante(service_catalogue):
    resultats = service_catalogue.rechercher(categorie="Bijoux")

    assert resultats == []


def test_filtrage_par_intervalle_de_prix(service_catalogue):
    resultats = service_catalogue.rechercher(
        prix_min=Decimal("100"),
        prix_max=Decimal("230"),
    )

    assert [p.sku for p in resultats] == ["ARG-250", "POT-12"]


def test_tri_par_prix_croissant(service_catalogue):
    resultats = service_catalogue.rechercher()

    assert [p.prix for p in resultats] == [
        Decimal("149.90"),
        Decimal("220.00"),
        Decimal("269.00"),
    ]


def test_combinaison_des_filtres(service_catalogue):
    resultats = service_catalogue.rechercher(
        texte="argan",
        categorie="Huiles",
        prix_min=Decimal("200"),
    )

    assert [p.sku for p in resultats] == ["ARG-500"]


def test_intervalle_de_prix_inverse(service_catalogue):
    resultats = service_catalogue.rechercher(
        prix_min=Decimal("300"),
        prix_max=Decimal("100"),
    )

    assert resultats == []


def test_recherche_sans_resultat(service_catalogue):
    resultats = service_catalogue.rechercher(texte="ordinateur")

    assert resultats == []
