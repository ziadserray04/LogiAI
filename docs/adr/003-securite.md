# ADR 003 : Sécurité de l'API LogiAI

## Décision 1 : où transmettre la clé API (en-tête, URL ou corps) ?

- Notre choix : transmettre la clé API dans l'en-tête HTTP `X-API-Key`.
- Ce que les autres options feraient perdre : une clé placée dans l'URL peut apparaître dans les journaux, l'historique du navigateur ou les outils de surveillance. Une clé placée dans le corps est moins adaptée à un mécanisme d'authentification HTTP standard.

## Décision 2 : quelles origines autoriser avec CORS ?

- Notre choix : autoriser uniquement les origines nécessaires :
  - `http://localhost:5500`
  - `http://127.0.0.1:5500`
- Ce que l'option `*` ferait perdre : le contrôle précis des origines autorisées, en permettant à n'importe quel site d'effectuer des requêtes depuis un navigateur.
