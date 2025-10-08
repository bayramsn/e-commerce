from __future__ import annotations

from rest_framework import serializers

from .models import Category, Product, ProductImage, ProductReview, ProductVariant


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'label']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['url', 'position']


class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ['id', 'name', 'price', 'stock']


class ProductReviewSerializer(serializers.ModelSerializer):
    rating = serializers.DecimalField(max_digits=3, decimal_places=1, coerce_to_string=False)

    class Meta:
        model = ProductReview
        fields = ['id', 'author', 'rating', 'comment', 'date']


class ProductSerializer(serializers.ModelSerializer):
    shortDescription = serializers.CharField(source='short_description')
    rating = serializers.DecimalField(max_digits=3, decimal_places=1, coerce_to_string=False)
    images = serializers.SerializerMethodField()
    reviews = ProductReviewSerializer(many=True, read_only=True)
    variants = ProductVariantSerializer(many=True, read_only=True)
    categoryLabel = serializers.CharField(source='category.label', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'slug',
            'price',
            'currency',
            'shortDescription',
            'description',
            'category',
            'categoryLabel',
            'tags',
            'featured',
            'stock',
            'rating',
            'images',
            'variants',
            'reviews',
        ]

    def get_images(self, obj: Product) -> list[str]:
        return [image.url for image in obj.images.all()]
