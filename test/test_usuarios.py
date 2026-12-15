from fastapi.testclient import TestClient

# from app.maincompl import app
from app.main import app

client = TestClient(app)


def test_listar_reservas():
    response = client.get("/reservas/n1")

    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# def test_acceso_sin_token():
#     respuesta = client.get("/usuariosprotegidos/privado")
#     assert respuesta.status_code == 401


# def test_token_invalido():
#     respuesta = client.get(
#         "/usuariosprotegidos/privado", headers={"Authorization": "Bearer token_falso"}
#     )
#     assert respuesta.status_code == 401


# def test_docs_disponible():
#     respuesta = client.get("/docs")
#     assert respuesta.status_code == 200


# def test_registro_usuario(client):
#     respuesta = client.post(
#         "/usuarios/registro",
#         json={"email": "prueba@test.com", "password": "Clave123456"},
#     )

#     assert respuesta.status_code == 200

#     datos = respuesta.json()

#     assert datos["id"] > 0
#     assert datos["email"] == "prueba@test.com"
#     assert "hashed_password" not in datos


# def test_login_usuario(client):
#     client.post(
#         "/usuarios/registro",
#         json={"email": "login@test.com", "password": "Clave123456"},
#     )

#     respuesta = client.post(
#         "/usuarios/login", json={"email": "login@test.com", "password": "Clave123456"}
#     )

#     assert respuesta.status_code == 200
#     assert "access_token" in respuesta.json()
#     assert respuesta.json()["token_type"] == "bearer"


# def test_login_password_incorrecta(client):
#     client.post(
#         "/usuarios/registro",
#         json={"email": "error@test.com", "password": "Clave123456"},
#     )

#     respuesta = client.post(
#         "/usuarios/login",
#         json={"email": "error@test.com", "password": "ClaveIncorrecta"},
#     )

#     assert respuesta.status_code == 401


# def test_acceso_con_token(client):
#     client.post(
#         "/usuarios/registro",
#         json={"email": "protegido@test.com", "password": "Clave123456"},
#     )

#     login = client.post(
#         "/usuarios/login",
#         json={"email": "protegido@test.com", "password": "Clave123456"},
#     )

#     token = login.json()["access_token"]

#     respuesta = client.get(
#         "/usuariosprotegidos/privado", headers={"Authorization": f"Bearer {token}"}
#     )

#     assert respuesta.status_code == 200
