# Compte rendu : tester, sécuriser et appeler l'API LogiAI

**Nom :** Ziad Serray
**Groupe :** G3
**Projet :** LogiAI – Atelier 4

## 1. Casser son API (activité 1)

| Cas | Requête (corps ou URL) | Résultat prévu | Résultat obtenu |
|---|---|---:|---:|
| Champ manquant | `poids_kg` absent | 422 | 422 |
| Valeur absurde | `poids_kg = 99999` | 422 | 422 |
| Texte au lieu d'un nombre | `distance_km = "cent vingt"` | 422 | 422 |
| Champ en trop | Ajout du champ `ville` | 422 | 422 |
| Mauvaise route | `/v1/route-inconnue` | 404 | 404 |

**Conclusion :** aucune des cinq requêtes testées n'a été acceptée alors qu'elle aurait dû être refusée.

## 2. Les 2 bugs (activité 2)

| Bug | Test qui l'a révélé | Comportement avant correction | Correction |
|---|---|---|---|
| 1 | `heure_depart = 24` | Requête acceptée (HTTP 200) | Remplacement de `le=24` par `le=23` |
| 2 | `nb_arrets = -1` | Requête acceptée (HTTP 200) | Ajout de `ge=0` |

**Résultat des tests à la fin de l'activité 2 :**

`50 passed, 1 warning in 3.17s`

Ces corrections permettent de renforcer la validation des données reçues par l'API.

## 3. La clé API (sprint 1)

La fonction `verify_api_key()` permet de vérifier la clé API envoyée dans l'en-tête HTTP `X-API-Key`.

```python
def verify_api_key(x_api_key: str | None = Header(default=None)) -> str:
    if not x_api_key:
        raise HTTPException(
            status_code=401,
            detail="Clé API manquante",
            headers={"WWW-Authenticate": "ApiKey"},
        )

    if _egal(x_api_key, config.ADMIN_KEY):
        return "admin"

    if _egal(x_api_key, config.API_KEY):
        return "user"

    raise HTTPException(
        status_code=401,
        detail="Clé API invalide",
        headers={"WWW-Authenticate": "ApiKey"},
    )
```

### Vérifications de l'authentification et des autorisations

| Requête | Code HTTP obtenu |
|---|---:|
| `/v1/predict` sans clé | 401 |
| `/v1/predict` avec une fausse clé | 401 |
| `/v1/predict` avec une clé utilisateur | 200 |
| `/v1/model-info` avec une clé utilisateur | 403 |
| `/v1/model-info` avec une clé administrateur | 200 |
| `/health` sans clé | 200 |

**Conclusion :**
- La route `/health` reste accessible sans authentification.
- La route `/v1/predict` nécessite une clé API valide.
- La route `/v1/model-info` est réservée aux administrateurs.

### Protection des clés API

Les clés API sont stockées dans un fichier `.env` et chargées à partir des variables d'environnement.

Le fichier `.env` est ignoré par Git afin d'éviter de publier des informations sensibles dans le dépôt GitHub.

## 4. Le client web (sprint 2)

Le fichier client corrigé est `web/index_atelier4_correction.html`.

### Fonctionnement de fetch

Le client web utilise `fetch()` pour communiquer avec l'API LogiAI.

La requête :
- Utilise la méthode HTTP `POST`.
- Envoie les données de livraison au format JSON.
- Transmet la clé API dans l'en-tête `X-API-Key`.
- Récupère la réponse de l'API avec `response.json()`.

### Gestion des réponses et des erreurs

Le client web prend en charge plusieurs situations :

- **Livraison normale :** affichage de la prédiction et de la probabilité de retard.
- **Clé API incorrecte :** affichage d'une erreur HTTP 401.
- **Accès non autorisé :** affichage d'une erreur HTTP 403.
- **Données invalides :** affichage des erreurs de validation HTTP 422, par exemple lorsqu'une valeur de pluie dépasse la limite autorisée.
- **Erreur serveur :** prise en charge d'une erreur HTTP 503.
- **Erreur réseau ou CORS :** affichage d'un message explicatif.

Le bouton est désactivé pendant l'appel à l'API puis réactivé à la fin de la requête, même lorsqu'une erreur survient.

### Vérification JavaScript

Le code JavaScript intégré dans le fichier HTML a été extrait dans un fichier temporaire puis vérifié avec la commande :

```powershell
node --check .\script_verification.js
```

Aucune erreur de syntaxe JavaScript n'a été détectée.

### Expérience CORS

La configuration CORS de l'API autorise uniquement les origines suivantes :

- `http://localhost:5500`
- `http://127.0.0.1:5500`

Une page servie depuis `http://localhost:5501` n'est donc pas autorisée à effectuer des requêtes depuis le navigateur.

`curl` peut néanmoins fonctionner, car CORS est une restriction appliquée par les navigateurs et non une interdiction générale des requêtes HTTP.

### Où voit-on la clé API dans F12 ?

Dans les outils de développement du navigateur :
1. Ouvrir l'onglet **Network**.
2. Sélectionner la requête envoyée à l'API.
3. Consulter la section **Request Headers**.
4. Repérer l'en-tête `X-API-Key`.

## 5. Questions de compréhension

### 1. Quelle est la différence entre 401, 403 et 422 ?

- **401 Unauthorized :** la clé API est absente ou invalide.
- **403 Forbidden :** l'utilisateur est authentifié, mais ne possède pas les autorisations nécessaires.
- **422 Unprocessable Entity :** les données envoyées ne respectent pas les règles de validation de l'API.

### 2. Pourquoi la clé API n'est-elle ni dans le code ni dans Git ?

Pour protéger les informations sensibles et éviter leur exposition publique. Les clés sont stockées dans un fichier `.env`, ignoré par Git.

### 3. Pourquoi utiliser `compare_digest` plutôt que `==` ?

`compare_digest` effectue une comparaison en temps constant, ce qui limite les risques d'attaques par analyse du temps de comparaison.

### 4. Pourquoi `curl` fonctionne-t-il alors que la page du port 5501 est bloquée ?

Parce que CORS est une restriction de sécurité appliquée par les navigateurs. `curl` n'applique pas cette restriction et peut donc envoyer directement des requêtes HTTP.

### 5. Pourquoi la validation faite par le navigateur ne remplace-t-elle pas celle de l'API ?

Parce qu'un utilisateur peut contourner la validation du navigateur et envoyer directement une requête HTTP à l'API. La validation côté serveur est donc indispensable pour garantir la sécurité et la cohérence des données.

## 6. Lien de la Pull Request

**Dépôt GitHub :**
https://github.com/ziadserray04/LogiAI

**Pull Request :**
https://github.com/ziadserray04/LogiAI/pull/1

## 7. Conclusion générale

Au cours de cet atelier, nous avons testé et renforcé l'API LogiAI.

Nous avons identifié et corrigé des problèmes de validation, mis en place une authentification par clé API, séparé les droits utilisateur et administrateur, configuré CORS et développé un client web capable de communiquer avec l'API.

Cet atelier nous a permis de mieux comprendre la validation des données, la sécurité des API REST, la gestion des autorisations et la communication entre un client web et un serveur.
