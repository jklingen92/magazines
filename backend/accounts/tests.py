import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()
PW = 'correct-horse-battery'


@pytest.fixture
def client():
    return APIClient(enforce_csrf_checks=True)


def csrf(client):
    token = client.get('/api/auth/csrf/').json()['csrfToken']
    return {'HTTP_X_CSRFTOKEN': token}


@pytest.mark.django_db
def test_register_login_logout_flow(client):
    h = csrf(client)
    r = client.post('/api/auth/register/', {'email': 'A@Example.com', 'password': PW}, format='json', **h)
    assert r.status_code == 201
    assert User.objects.get().email == 'a@example.com'
    assert client.get('/api/auth/me/').status_code == 200

    h = csrf(client)
    assert client.post('/api/auth/logout/', **h).status_code == 204
    assert client.get('/api/auth/me/').status_code in (401, 403)

    h = csrf(client)
    r = client.post('/api/auth/login/', {'email': 'A@example.com', 'password': PW}, format='json', **h)
    assert r.status_code == 200
    assert client.get('/api/auth/me/').json()['email'] == 'a@example.com'


@pytest.mark.django_db
def test_login_rejects_bad_password(client):
    User.objects.create_user('a@example.com', PW)
    r = client.post('/api/auth/login/', {'email': 'a@example.com', 'password': 'nope'}, format='json', **csrf(client))
    assert r.status_code == 400


@pytest.mark.django_db
def test_post_without_csrf_rejected(client):
    r = client.post('/api/auth/register/', {'email': 'a@example.com', 'password': PW}, format='json')
    assert r.status_code == 403


@pytest.mark.django_db
def test_duplicate_email_rejected(client):
    User.objects.create_user('a@example.com', PW)
    r = client.post('/api/auth/register/', {'email': 'A@example.com', 'password': PW}, format='json', **csrf(client))
    assert r.status_code == 400
