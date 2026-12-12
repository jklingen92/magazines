from rest_framework import serializers

from .models import Address, Subscription


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['id', 'label', 'name', 'line1', 'line2', 'city', 'region', 'postal_code', 'country']


class SubscriptionSerializer(serializers.ModelSerializer):
    magazine = serializers.SerializerMethodField()
    address = AddressSerializer(read_only=True)

    class Meta:
        model = Subscription
        fields = ['id', 'magazine', 'status', 'start_date', 'end_date', 'address', 'pause_start', 'pause_end']

    def get_magazine(self, obj):
        m = obj.magazine
        return {'id': m.id, 'title': m.title, 'slug': m.slug, 'cover_image_url': m.cover_image_url,
                'publisher': m.publisher.name}
