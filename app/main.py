"""API de gestion de tâches — projet du TP Jenkins n°3."""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Tâches", version="1.0.0")


class Tache(BaseModel):
    id: int
    titre: str
    terminee: bool = False


# Stockage en mémoire (suffisant pour le TP)
TACHES: dict[int, Tache] = {}


@app.get("/health")
def health():
    """Vérifie que l'API répond."""
    return {"statut": "ok"}


@app.get("/taches")
def lister_taches():
    """Retourne la liste des tâches."""
    return list(TACHES.values())
