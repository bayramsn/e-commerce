from __future__ import annotations

from django.db.models import Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.prefetch_related('images', 'reviews', 'variants', 'category')
    serializer_class = ProductSerializer
    lookup_field = 'slug'

    def get_queryset(self):  # type: ignore[override]
        queryset = super().get_queryset()
        category = self.request.query_params.get('category')
        search = self.request.query_params.get('search')
        featured = self.request.query_params.get('featured')

        if category:
            queryset = queryset.filter(category_id=category)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search)
                | Q(short_description__icontains=search)
                | Q(description__icontains=search)
                | Q(tags__icontains=search)
            )
        if featured:
            if featured.lower() in {'1', 'true', 'yes'}:
                queryset = queryset.filter(featured=True)
            elif featured.lower() in {'0', 'false', 'no'}:
                queryset = queryset.filter(featured=False)
        return queryset

    @action(detail=False, methods=['get'])
    def trending(self, request):
        queryset = self.get_queryset().order_by('-rating')[:8]
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
