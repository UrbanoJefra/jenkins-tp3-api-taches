import pytest
from fastapi.testclient import TestClient

from app.main import TACHES, app


@pytest.fixture(autouse=True)
def vider_taches():
    """Chaque test démarre avec une liste de tâches vide."""
    TACHES.clear()
    yield
    TACHES.clear()


@pytest.fixture
def client():
    return TestClient(app)
