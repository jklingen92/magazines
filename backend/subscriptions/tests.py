import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework.test import APIClient

from catalog.models import Magazine, Publisher

from .models import Address, Subscription

User = get_user_model()


def make_sub(user, title):
    pub = Publisher.objects.get_or_create(name='Pub')[0]
    mag = Magazine.objects.create(publisher=pub, title=title, slug=title.lower())
    addr = Address.objects.create(user=user, name='N', line1='1 St', city='C', postal_code='1', country='US')
    return Subscription.objects.create(user=user, magazine=mag, start_date='2026-01-01', address=addr)


@pytest.fixture
def users(db):
    return User.objects.create_user('a@example.com', 'pw-a-12345'), User.objects.create_user('b@example.com', 'pw-b-12345')


def test_list_returns_only_own(users):
    a, b = users
    mine, theirs = make_sub(a, 'Mine'), make_sub(b, 'Theirs')
    c = APIClient()
    c.force_authenticate(a)
    r = c.get('/api/subscriptions/')
    assert r.status_code == 200
    assert [s['id'] for s in r.json()] == [mine.id]
    assert r.json()[0]['magazine']['title'] == 'Mine'
    assert r.json()[0]['address']['line1'] == '1 St'
    assert theirs.id not in [s['id'] for s in r.json()]


def test_detail_hides_other_users(users):
    a, b = users
    mine, theirs = make_sub(a, 'Mine'), make_sub(b, 'Theirs')
    c = APIClient()
    c.force_authenticate(a)
    assert c.get(f'/api/subscriptions/{mine.id}/').status_code == 200
    assert c.get(f'/api/subscriptions/{theirs.id}/').status_code == 404


def test_requires_auth(db):
    assert APIClient().get('/api/subscriptions/').status_code in (401, 403)


def test_demo_fixture_loads(db):
    call_command('loaddata', 'demo')
    demo = User.objects.get(email='demo@example.com')
    assert demo.check_password('demo-password')
    assert demo.subscriptions.count() == 3
    c = APIClient()
    c.force_authenticate(demo)
    assert len(c.get('/api/subscriptions/').json()) == 3
