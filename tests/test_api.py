from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'


def test_register_and_login():
    email = 'student@example.com'
    register = client.post('/api/v1/auth/register', json={
        'email': email,
        'phone': '+966500000001',
        'password': 'StrongPass123',
        'role': 'student'
    })
    assert register.status_code == 200

    login = client.post('/api/v1/auth/login', json={
        'email': email,
        'password': 'StrongPass123'
    })
    assert login.status_code == 200
    assert 'access_token' in login.json()
