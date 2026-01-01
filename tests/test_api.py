import pytest

from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_hello(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json == {"message": "Hello world!"}

def test_square(client):
    response = client.get("/square/4")
    assert response.status_code == 200
    assert response.json == {"Shape": "Square",
                             "Area": 16}
    
def test_echo(client):
    response = client.get("echo/?arg1=Hello&arg2=World!")
    assert response.status_code == 200
    assert response.json == {"arg1": "Hello",
                             "arg2": "World!"}
