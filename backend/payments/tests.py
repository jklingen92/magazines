import logging

import pytest
from django.contrib.auth import get_user_model
from django.db import connection

from payments import get_provider
from payments.base import PaymentError
from payments.fake import FakeProvider

CARD = '4242424242424242'
FORM = {'card_number': CARD, 'exp_month': 12, 'exp_year': 2030}


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(email='p@example.com', password='correct-horse-battery')


def test_get_provider_uses_setting():
    assert isinstance(get_provider(), FakeProvider)


def test_setup_session(user):
    s = FakeProvider().create_setup_session(user)
    assert s['provider'] == 'fake' and s['session_id']


def test_attach(user):
    info = FakeProvider().attach(user, {**FORM, 'card_number': '4242 4242 4242 4242'})
    assert info.token.startswith('fake_pm_')
    assert (info.brand, info.last4, info.exp_month, info.exp_year) == ('visa', '4242', 12, 2030)
    assert CARD not in info.token


@pytest.mark.parametrize('number', ['', 'abcd', '1234', '4242-4242-4242-4242'])
def test_attach_rejects_bad_number(user, number):
    with pytest.raises(PaymentError) as e:
        FakeProvider().attach(user, {**FORM, 'card_number': number})
    assert number not in str(e.value) or number == ''


def test_attach_rejects_bad_expiry(user):
    with pytest.raises(PaymentError):
        FakeProvider().attach(user, {**FORM, 'exp_month': 13})
    with pytest.raises(PaymentError):
        FakeProvider().attach(user, {'card_number': CARD})


def test_detach(user):
    p = FakeProvider()
    p.detach(p.attach(user, FORM).token)
    with pytest.raises(PaymentError):
        p.detach('bogus')


def test_no_card_number_in_db_or_logs(user, caplog):
    caplog.set_level(logging.DEBUG)
    p = get_provider()
    p.create_setup_session(user)
    info = p.attach(user, FORM)
    p.detach(info.token)
    with pytest.raises(PaymentError):
        p.attach(user, {**FORM, 'card_number': '4000000000000000x'})

    assert CARD not in caplog.text
    assert '4000000000000000' not in caplog.text
    dump = '\n'.join(connection.connection.iterdump())
    assert CARD not in dump
