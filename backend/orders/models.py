from __future__ import annotations

import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.crypto import get_random_string

from catalog.models import Product


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Ödeme Bekleniyor'
        PAID = 'paid', 'Ödeme Alındı'
        CANCELLED = 'cancelled', 'İptal Edildi'
        FULFILLED = 'fulfilled', 'Gönderildi'

    class PaymentStatus(models.TextChoices):
        PENDING = 'pending', 'Beklemede'
        AUTHORIZED = 'authorized', 'Onaylandı'
        DECLINED = 'declined', 'Reddedildi'

    public_id = models.CharField(max_length=26, unique=True, editable=False)
    reference = models.CharField(max_length=18, unique=True, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name='orders',
        blank=True,
        null=True,
    )
    email = models.EmailField()
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    address = models.CharField(max_length=300)
    city = models.CharField(max_length=120)
    district = models.CharField(max_length=120)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=120, default='Türkiye')
    company = models.CharField(max_length=180, blank=True, default='')
    notes = models.TextField(blank=True, default='')

    subtotal = models.PositiveIntegerField(default=0)
    discount = models.PositiveIntegerField(default=0)
    delivery_fee = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    currency = models.CharField(max_length=5, default='TRY')

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    payment_method = models.CharField(max_length=20, default='card')
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )

    estimated_delivery = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:  # pragma: no cover
        return f"Sipariş #{self.reference}"

    def save(self, *args, **kwargs):
        if not self.public_id:
            self.public_id = uuid.uuid4().hex[:26]
        if not self.reference:
            self.reference = get_random_string(12).upper()
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.PROTECT)
    product_name = models.CharField(max_length=200)
    product_slug = models.SlugField(max_length=200)
    quantity = models.PositiveIntegerField()
    unit_price = models.PositiveIntegerField()
    line_total = models.PositiveIntegerField()
    currency = models.CharField(max_length=5, default='TRY')
    variant_name = models.CharField(max_length=120, blank=True, default='')

    class Meta:
        ordering = ['product_name']

    def __str__(self) -> str:  # pragma: no cover
        return f"{self.product_name} x {self.quantity}"


class PaymentRecord(models.Model):
    class Status(models.TextChoices):
        SUCCESS = 'success', 'Başarılı'
        PENDING = 'pending', 'Beklemede'
        FAILED = 'failed', 'Başarısız'

    order = models.OneToOneField(Order, related_name='payment', on_delete=models.CASCADE)
    provider = models.CharField(max_length=40, default='manual')
    method = models.CharField(max_length=20)
    amount = models.PositiveIntegerField()
    currency = models.CharField(max_length=5, default='TRY')
    status = models.CharField(max_length=20, choices=Status.choices)
    transaction_id = models.CharField(max_length=64, unique=True)
    card_holder = models.CharField(max_length=120, blank=True, default='')
    card_last4 = models.CharField(max_length=4, blank=True, default='')
    card_expiry = models.CharField(max_length=7, blank=True, default='')
    processed_at = models.DateTimeField(default=timezone.now)
    raw_response = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['-processed_at']

    def __str__(self) -> str:  # pragma: no cover
        return f"Ödeme {self.transaction_id} ({self.get_status_display()})"

    @staticmethod
    def generate_transaction_id() -> str:
        return uuid.uuid4().hex