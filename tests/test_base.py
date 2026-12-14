def test_health(client):
    reponse = client.get("/health")
    assert reponse.status_code == 200
    assert reponse.json() == {"statut": "ok"}


def test_liste_vide(client):
    reponse = client.get("/taches")
    assert reponse.status_code == 200
    assert reponse.json() == []
