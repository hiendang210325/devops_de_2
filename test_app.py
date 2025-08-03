import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hello_route(client):
    """Test that /hello route returns correct content"""
    response = client.get('/hello')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == "Hello CI/CD" 