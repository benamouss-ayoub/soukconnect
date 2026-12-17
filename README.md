# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

**Réalisation :** Projet individuel
**Année universitaire :** 2026–2027

## 1. Choix de la pile technique – Mini-ADR

| Technologie | Justification |
|---|---|
| Python | Implémentation de la logique métier. |
| FastAPI | Exposition du domaine par une API REST. |
| Pydantic | Validation des données et définition des DTO. |
| Uvicorn | Exécution du serveur FastAPI. |
| HTML, CSS et JavaScript | Interface web connectée à l'API avec `fetch`. |
| TF-IDF | Recherche des passages pertinents dans les documents FAQ. |
| Pytest et pytest-cov | Tests automatisés et mesure de la couverture. |
| Ruff | Vérification et formatage du code. |
| HTTPX | Tests de l'API sans navigateur via TestClient. |

Les dépôts utilisent un stockage en mémoire. Une version PostgreSQL pourrait conserver les mêmes méthodes de dépôt.

## 2. Installation

Cloner le dépôt :

```bash
git clone https://github.com/benamouss-ayoub/soukconnect.git
cd soukconnect
```

Créer l'environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement :

```powershell
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux / macOS
source .venv/bin/activate
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

Copier les documents FAQ et le jeu d'évaluation fournis dans la page « Données et fichiers » du TP8 :

```text
donnees/
├── eval_assistant.json
└── faq/
    ├── cooperatives.md
    ├── livraison.md
    ├── paiement.md
    └── retours.md
```

## 3. Lancement

Depuis la racine du projet :

```bash
uvicorn soukconnect.api:app --reload
```

Interface web :

http://127.0.0.1:8000/

Documentation interactive de l'API :

http://127.0.0.1:8000/docs

Documentation OpenAPI :

http://127.0.0.1:8000/openapi.json

Arrêter le serveur avec `Ctrl + C`.

## 4. Architecture

L'architecture sépare l'API, les services, le domaine et les dépôts.

- **Domaine :** produits, clients, paniers, commandes et paiements.
- **Repository (`depots.py`) :** rangement et récupération des paniers et commandes.
- **Factory (`fabrique_paiement.py`) :** création du moyen de paiement demandé.
- **Facade (`service_commande.py`) :** orchestration de la réservation du stock, du paiement et des événements.
- **Service catalogue (`service_catalogue.py`) :** recherche dans le catalogue par texte, catégorie et fourchette de prix.
- **DTO (`schemas.py`) :** validation des données reçues et définition des données exposées.
- **API (`api.py`) :** réception des requêtes HTTP, délégation aux services et réponses.
- **Interface web (`web/`) :** interface connectée à l'API.
- **Assistant (`assistant.py`) :** recherche documentaire dans les FAQ de la boutique.

## 5. Contrat de l'API REST

Préfixe des routes : `/api/v1`

| Méthode | Ressource | Succès | Erreurs |
|---|---|---|---|
| GET | `/produits?q=&categorie=&prixMin=&prixMax=` | 200 | 422 |
| GET | `/produits/{sku}` | 200 | 404 |
| POST | `/paniers` · `/paniers/{id}/lignes` | 201 · 200 | 404, 409, 422 |
| POST | `/commandes` | 201 | 400, 402, 409 |
| GET | `/commandes/{numero}` | 200 | 403, 404 |
| POST · DELETE | `/commandes/{numero}/expedition` · `/commandes/{numero}` | 200 · 204 | 409 |
| POST | `/assistant/questions` | 200 | 422 |

Les montants du contrat sont exprimés en centimes entiers. Les entrées sont validées avec Pydantic.

## 6. Limites connues

- Les dépôts utilisent un stockage en mémoire : les données sont réinitialisées au redémarrage de l'application.
- Le contrôle d'accès aux commandes est simplifié. En production, une authentification par jeton serait nécessaire.
- L'assistant utilise une génération extractive hors ligne par défaut. Un générateur Ollama local est disponible en option.

## 7. Tableau de bord SonarQube

### Capture 1

![SonarQube - Capture 1](<Capture d’écran 2026-12-16 174007.png>)

### Capture 2

![SonarQube - Capture 2](<Capture d’écran 2026-12-16 174045.png>)

### Capture 3

![SonarQube - Capture 3](<Capture d’écran 2026-12-16 174105.png>)

### Capture 4

![SonarQube - Capture 4](<Capture d’écran 2026-12-16 174125.png>)

---

INNIA · Institut National du Numérique et de l'Intelligence Artificielle
Université Hassan 1er – Settat
M114 · Développement web et génie logiciel · 1re année du cycle ingénieur · 2026–2027
