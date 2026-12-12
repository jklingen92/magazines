from django.conf import settings
from django.db import models


class Address(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='addresses')
    label = models.CharField(max_length=100, blank=True)
    name = models.CharField(max_length=200)
    line1 = models.CharField(max_length=200)
    line2 = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=2, help_text='ISO 3166-1 alpha-2')
    is_default = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = 'addresses'

    def __str__(self):
        return f'{self.label or self.line1} ({self.user})'


class PaymentMethodRef(models.Model):
    """Reference to a payment method stored with the provider. Never store raw card data."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payment_methods')
    provider = models.CharField(max_length=50)
    provider_token = models.CharField(max_length=200)
    brand = models.CharField(max_length=50, blank=True)
    last4 = models.CharField(max_length=4, blank=True)
    exp_month = models.PositiveSmallIntegerField(null=True, blank=True)
    exp_year = models.PositiveSmallIntegerField(null=True, blank=True)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.brand} ****{self.last4}'


class Subscription(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active'
        PAUSED = 'paused'
        CANCELLED = 'cancelled'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subscriptions')
    magazine = models.ForeignKey('catalog.Magazine', on_delete=models.PROTECT, related_name='subscriptions')
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.ACTIVE)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    external_ref = models.CharField(max_length=200, blank=True)
    address = models.ForeignKey(Address, on_delete=models.PROTECT, related_name='subscriptions')
    payment_method = models.ForeignKey(
        PaymentMethodRef, null=True, blank=True, on_delete=models.SET_NULL, related_name='subscriptions')
    pause_start = models.DateField(null=True, blank=True)
    pause_end = models.DateField(null=True, blank=True)

    def __str__(self):
        return f'{self.user}: {self.magazine} ({self.status})'
