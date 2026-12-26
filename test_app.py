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
    response = client.post("/", data={"numbers": "abc", "algo": "merge"})
    assert b"Please enter numbers" in response.data

def test_unknown_algo(client):
    response = client.post("/", data={"numbers": "5 3", "algo": "nope"})
    assert b"Unknown algorithm" in response.data