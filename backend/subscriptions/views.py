from rest_framework import viewsets

from .models import Subscription
from .serializers import SubscriptionSerializer


class SubscriptionViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SubscriptionSerializer

    def get_queryset(self):
        # Scoped to the requester so other users' ids 404 rather than leak.
        return (Subscription.objects.filter(user=self.request.user)
                .select_related('magazine__publisher', 'address').order_by('id'))
