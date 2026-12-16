# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Empiler / dépiler | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Enfiler / défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (`dict`) | Recherche par clé | O(1) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Suppression en tête | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.


## Résultats des mesures

| n | Linéaire (ms) | Index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.15581 | 0.00032 | 0.18540 | 0.08600 |
| 10 000 | 0.71612 | 0.00021 | 8.09740 | 1.30210 |
| 100 000 | 12.54012 | 0.00017 | 1313.02700 | 11.50820 |

## Interprétation

- La recherche linéaire devient plus lente lorsque le nombre de produits augmente.
- L'index par dictionnaire conserve un temps d'accès très faible : O(1) en moyenne.
- Vider une liste avec pop(0) devient très coûteux car les éléments restants sont décalés à chaque suppression.
- deque.popleft() est beaucoup plus efficace pour vider une file, avec un coût total linéaire O(n).

La recherche par index est donc préférable pour retrouver un produit par SKU, et deque est préférable pour traiter les commandes dans l'ordre d'arrivée.