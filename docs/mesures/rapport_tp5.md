# Rapport de mesures · TP5

**Étudiant :** Ayoub Benamouss  
**Binôme :** Travail individuel (aucun binôme)  
**Professeur :** Mouhsine LAKHDISSI 
**Date :** 16/12/2026  
**Machine :** HP EliteBook 830 G6 — Intel Core i5 (8e génération), RAM 8 Go  
**Python :** 3.14.7

## 1. Prédictions

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k) | Environ 1,7 unités |
| Liste triée + bisect | O(log n + k) | Environ 1,7 unités |
| Construction de l'arbre avec des prix déjà triés | O(n²) | Doubler n multiplie le temps par 4 |

## 2. Mesures

| n | Hauteur de l'arbre | Linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0.3699 | 0.0119 | 0.0031 |
| 10 000 | 30 | 3.5212 | 0.0135 | 0.0036 |
| 100 000 | 39 | 22.5933 | 0.0131 | 0.0027 |

### Construction d'un arbre dégénéré

| n | Hauteur | Temps de construction (ms) |
|---:|---:|---:|
| 1 000 | 1 000 | 268.2 |
| 2 000 | 2 000 | 726.1 |
| 4 000 | 4 000 | 2906.0 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. **Comparaison des prédictions et des mesures :** le filtre linéaire devient plus lent lorsque le nombre de produits augmente. Entre 1 000 et 100 000 produits, son temps passe de 0.3699 ms à 22.5933 ms. L'arbre et bisect restent beaucoup plus rapides, avec des temps presque constants dans nos mesures.

2. **Explication des écarts :** les temps réels peuvent varier à cause des constantes d'exécution, du cache du processeur, du ramasse-miettes et du coût des comparaisons Decimal. Les petites variations de temps pour l'arbre et bisect sont aussi liées à la précision des mesures.

3. **Structure recommandée :** je recommande un arbre binaire de recherche pour rechercher les produits entre 100 et 300 DH, à condition qu'il reste équilibré. Les mesures montrent que sa hauteur passe seulement de 23 à 39 entre 1 000 et 100 000 produits. Un arbre dégénéré peut atteindre une hauteur égale à n et rendre les opérations beaucoup plus lentes. Pour un catalogue peu modifié, une liste triée avec bisect est également une bonne solution.