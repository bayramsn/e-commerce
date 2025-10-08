from __future__ import annotations

from rest_framework import generics, permissions

from .models import Order
from .serializers import OrderCreateSerializer, OrderDetailSerializer


class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self) -> dict[str, object]:
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def perform_create(self, serializer: OrderCreateSerializer) -> None:
        serializer.save()


class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderDetailSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'public_id'

    def get_queryset(self):
        return (
            Order.objects.select_related('payment')
            .prefetch_related('items')
            .filter(user=self.request.user)
        )
