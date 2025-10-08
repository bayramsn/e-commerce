from __future__ import annotations

from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    id = models.SlugField(primary_key=True, max_length=50)
    label = models.CharField(max_length=120)

    class Meta:
        ordering = ['label']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self) -> str:  # pragma: no cover
        return self.label


class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    short_description = models.CharField(max_length=240)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    price = models.PositiveIntegerField()
    currency = models.CharField(max_length=5, default='TRY')
    featured = models.BooleanField(default=False)
    stock = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    tags = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-rating', 'name']

    def save(self, *args, **kwargs):  # pragma: no cover - deterministic slug fallback
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:  # pragma: no cover
        return self.name


class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    name = models.CharField(max_length=120)
    price = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['name']

    def __str__(self) -> str:  # pragma: no cover
        return f"{self.product.name} - {self.name}"


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    url = models.URLField(max_length=500)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['position']

    def __str__(self) -> str:  # pragma: no cover
        return f"Image for {self.product.name}"


class ProductReview(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    author = models.CharField(max_length=120)
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    comment = models.TextField()
    date = models.DateField()

    class Meta:
        ordering = ['-date']

    def __str__(self) -> str:  # pragma: no cover
        return f"{self.product.name} review by {self.author}"
