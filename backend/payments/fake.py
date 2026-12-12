import uuid

from .base import PaymentError, PaymentMethodInfo, PaymentProvider

TOKEN_PREFIX = 'fake_pm_'

_BRANDS = (
    ('visa', ('4',)),
    ('mastercard', ('51', '52', '53', '54', '55')),
    ('amex', ('34', '37')),
    ('discover', ('6011', '65')),
)


def _brand(number: str) -> str:
    for brand, prefixes in _BRANDS:
        if number.startswith(prefixes):
            return brand
    return 'unknown'


class FakeProvider(PaymentProvider):
    """Accepts test card numbers from the frontend form; never persists or logs them."""

    def create_setup_session(self, user) -> dict:
        return {'provider': 'fake', 'session_id': f'fake_seti_{uuid.uuid4().hex}'}

    def attach(self, user, setup_result: dict) -> PaymentMethodInfo:
        # Error messages deliberately omit the submitted values.
        number = ''.join(str(setup_result.get('card_number', '')).split())
        if not number.isdigit() or not 12 <= len(number) <= 19:
            raise PaymentError('Invalid card number')
        try:
            month = int(setup_result['exp_month'])
            year = int(setup_result['exp_year'])
        except (KeyError, TypeError, ValueError):
            raise PaymentError('Invalid expiry') from None
        if not 1 <= month <= 12:
            raise PaymentError('Invalid expiry')
        return PaymentMethodInfo(
            token=f'{TOKEN_PREFIX}{uuid.uuid4().hex}',
            brand=_brand(number),
            last4=number[-4:],
            exp_month=month,
            exp_year=year,
        )

    def detach(self, token: str) -> None:
        # Tokens are synthetic and stateless, so there is nothing to revoke.
        if not isinstance(token, str) or not token.startswith(TOKEN_PREFIX):
            raise PaymentError('Unknown payment token')
