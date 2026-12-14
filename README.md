# API Tâches — TP Jenkins n°3

API FastAPI de gestion de tâches, construite par Jenkins (Pipeline multibranches).

## Lancer en local

    python3 -m venv .venv
    . .venv/bin/activate
    pip install -r requirements.txt
    flake8 app tests        # qualité du code
    pytest -v               # tests
    uvicorn app.main:app --reload   # http://127.0.0.1:8000/docs

## Règles de l'équipe

- Pas de push direct sur `main` : une branche `feature/...` par fonctionnalité.
- Lancer `flake8` et `pytest` avant chaque push.
- Une Pull Request est fusionnée seulement si le build Jenkins de la branche est vert.
- Seule la branche `main` est déployée en staging.
