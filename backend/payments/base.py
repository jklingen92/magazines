from abc import ABC, abstractmethod
from dataclasses import dataclass


class PaymentError(Exception):
    """Raised for invalid payment input. Messages must never contain card numbers."""


@dataclass(frozen=True)
class PaymentMethodInfo:
    token: str
    brand: str
    last4: str
    exp_month: int
    exp_year: int


class PaymentProvider(ABC):
    @abstractmethod
    def create_setup_session(self, user) -> dict:
        """Return whatever the frontend needs to collect a card (JSON-serializable)."""

    @abstractmethod
    def attach(self, user, setup_result: dict) -> PaymentMethodInfo:
        """Turn the frontend's setup result into a stored-safe token plus display details."""

    @abstractmethod
    def detach(self, token: str) -> None:
        """Remove the payment method behind ``token``."""
