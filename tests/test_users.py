def get_token(client):
    # Cria o usuário
    res_create = client.post("/users/", json={
        "nome": "Felipe",
        "email": "felipe@test.com",
        "senha": "123"
    })
    assert res_create.status_code == 200 

    # Faz login
    response = client.post("/auth/login", json={
        "username": "Felipe"
    })
    
    assert response.status_code == 200, f"Login falhou: {response.json()}"
    return response.json()["access_token"]

def test_create_user(client):
    token = get_token(client)

    response = client.post(
        "/users/",
        json={
            "nome": "Outro",
            "email": "outro@test.com",
            "senha": "123"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["nome"] == "Outro"
    assert data["email"] == "outro@test.com"


def test_get_users(client):
    token = get_token(client)

    client.post(
        "/users/",
        json={
            "nome": "Teste",
            "email": "teste@test.com",
            "senha": "123"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    response = client.get("/users/")
    assert response.status_code == 200

    data = response.json()
    assert len(data) >= 1

def test_get_user_by_id(client):
    token = get_token(client)
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert "senha" not in data  
    assert data["nome"] == "Felipe"

def test_delete_user_authorized(client):
    token = get_token(client)

    response = client.delete(
        "/users/1", 
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Usuário deletado"

def test_create_user_unauthorized(client):
    response = client.post("/users/", json={
        "nome": "Novo", "email": "novo@test.com", "senha": "123"
    })
    assert response.status_code == 200
