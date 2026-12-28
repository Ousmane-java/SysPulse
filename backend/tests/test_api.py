def test_racine(client):
    assert client.get("/").status_code == 200


def test_liste_triee_par_date(client):
    titres = [a["title"] for a in client.get("/articles").json()]
    assert titres == ["Cluster", "Noyau Linux"]


def test_filtre_par_categorie(client):
    articles = client.get("/articles", params={"category": "Linux"}).json()
    assert [a["title"] for a in articles] == ["Noyau Linux"]


def test_detail_article(client):
    article = client.get("/articles/1").json()
    assert article["content"] == "c1"


def test_article_inconnu(client):
    assert client.get("/articles/999").status_code == 404


def test_favoris(client):
    params = {"user_email": "test@example.com", "article_id": 1}
    assert client.post("/favorites", params=params).status_code == 200
    assert client.post("/favorites", params=params).status_code == 400
    liste = client.get("/favorites", params={"user_email": "test@example.com"}).json()
    assert len(liste) == 1
    assert client.delete("/favorites", params=params).status_code == 200
    assert client.delete("/favorites", params=params).status_code == 404
