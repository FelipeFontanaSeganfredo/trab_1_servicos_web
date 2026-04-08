def test_create_car(client):
    from tests.test_users import get_token
    token = get_token(client)

    response = client.post(
        "/cars/",
        json={
            "marca": "Toyota",
            "modelo": "Corolla"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["marca"] == "Toyota"
    assert "owner_id" in data 
    assert data["owner_id"] is not None

def test_get_cars(client):
    response = client.get("/cars/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_car_authorized(client):
    from tests.test_users import get_token
    token = get_token(client)

    car_resp = client.post(
        "/cars/",
        json={"marca": "Ford", "modelo": "Ka"},
        headers={"Authorization": f"Bearer {token}"}
    )
    car_id = car_resp.json()["id"]

    response = client.put(
        f"/cars/{car_id}",
        json={"modelo": "Fiesta"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    assert response.json()["modelo"] == "Fiesta"

def test_delete_car_unauthorized(client):
    response = client.delete("/cars/1")
    assert response.status_code in [401, 403]