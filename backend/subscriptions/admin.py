from django.contrib import admin

from .models import Address, PaymentMethodRef, Subscription


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('label', 'name', 'city', 'country', 'user', 'is_default')
    search_fields = ('name', 'line1', 'user__email')


@admin.register(PaymentMethodRef)
class PaymentMethodRefAdmin(admin.ModelAdmin):
    list_display = ('user', 'provider', 'brand', 'last4', 'is_default')
    search_fields = ('user__email',)


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'magazine', 'status', 'start_date', 'end_date')
    list_filter = ('status',)
    search_fields = ('user__email', 'magazine__title', 'external_ref')
