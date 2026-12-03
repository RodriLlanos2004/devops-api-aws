from fastapi.testclient import TestClient

from app.main import APP_VERSION, app

client = TestClient(app)


def test_inicio_devuelve_version():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["version"] == APP_VERSION


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_crud_tareas():
    r = client.post("/tareas", json={"titulo": "Probar en Postman"})
    assert r.status_code == 201
    nueva = r.json()

    assert client.get(f"/tareas/{nueva['id']}").status_code == 200

    r = client.put(f"/tareas/{nueva['id']}", json={"titulo": "Probar en Postman", "completada": True})
    assert r.json()["completada"] is True

    assert client.delete(f"/tareas/{nueva['id']}").status_code == 204
    assert client.get(f"/tareas/{nueva['id']}").status_code == 404


def test_validacion_titulo_vacio():
    r = client.post("/tareas", json={"titulo": ""})
    assert r.status_code == 422
