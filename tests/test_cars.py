def test_create_car(client):
    response = client.post("/cars/", json={
        "marca": "Toyota",
        "modelo": "Corolla"
    })

    assert response.status_code == 200
    data = response.json()

    assert data["marca"] == "Toyota"
    assert data["modelo"] == "Corolla"


def test_get_cars(client):
    client.post("/cars/", json={
        "marca": "Honda",
        "modelo": "Civic"
    })

    response = client.get("/cars/")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == 1