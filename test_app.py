import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c

def test_index_get(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Number Sorter" in response.data

def test_sort_post(client):
    response = client.post("/", data={"numbers": "5 3 8 1", "algo": "merge"})
    assert response.status_code == 200
    assert b"1 3 5 8" in response.data

def test_bad_numbers(client):
    response = client.post("/api/sort", json={"numbers": "abc", "algo": "merge"})
    assert response.status_code == 400
    assert "error" in response.get_json()

def test_unknown_algo(client):
    response = client.post("/api/sort", json={"numbers": "5 3", "algo": "nope"})
    assert response.status_code == 400
    assert "Unknown algorithm" in response.get_json()["error"]

def test_api_sort(client):
    res = client.post("/api/sort", json={"numbers": "5 3 8 1", "algo": "merge"})
    assert res.status_code == 200
    assert res.get_json() == {"result": [1, 3, 5, 8]}

def test_api_bad_numbers(client):
    res = client.post("/api/sort", json={"numbers": "abc", "algo": "merge"})
    assert res.status_code == 400
    assert "error" in res.get_json()

def test_api_unknown_algo(client):
    res = client.post("/api/sort", json={"numbers": "5 3", "algo": "nope"})
    assert res.status_code == 400