from __future__ import annotations

from datetime import timedelta
from decimal import Decimal
from typing import Any

from django.db import transaction
from django.utils import timezone
from rest_framework import serializers

from catalog.models import Product

from .models import Order, OrderItem, PaymentRecord

DELIVERY_FEE = 79
DISCOUNT_THRESHOLD = 5000
DISCOUNT_RATE = Decimal('0.08')


class OrderItemInputSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)
    variant_name = serializers.CharField(required=False, allow_blank=True, default='')


class PaymentInputSerializer(serializers.Serializer):
    method = serializers.ChoiceField(choices=[('card', 'card'), ('transfer', 'transfer')])
    card_holder = serializers.CharField(required=False, allow_blank=True, max_length=120)
    card_number = serializers.CharField(required=False, allow_blank=True, max_length=24)
    expiry = serializers.CharField(required=False, allow_blank=True, max_length=7)
    cvv = serializers.CharField(required=False, allow_blank=True, max_length=4)


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = [
            'product_name',
            'product_slug',
            'quantity',
            'unit_price',
            'line_total',
            'currency',
            'variant_name',
        ]


class PaymentRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentRecord
        fields = [
            'provider',
            'method',
            'amount',
            'currency',
            'status',
            'transaction_id',
            'card_holder',
            'card_last4',
            'card_expiry',
            'processed_at',
        ]


class OrderDetailSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    payment = PaymentRecordSerializer(read_only=True)

    class Meta:
        model = Order
        fields = [
            'public_id',
            'reference',
            'status',
            'payment_status',
            'payment_method',
            'estimated_delivery',
            'subtotal',
            'discount',
            'delivery_fee',
            'total',
            'currency',
            'first_name',
            'last_name',
            'email',
            'phone',
            'address',
            'city',
            'district',
            'postal_code',
            'country',
            'company',
            'notes',
            'created_at',
            'items',
            'payment',
        ]


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True)
    payment = PaymentInputSerializer()
    kvkk_confirmed = serializers.BooleanField(write_only=True)

    class Meta:
        model = Order
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'address',
            'city',
            'district',
            'postal_code',
            'country',
            'company',
            'notes',
            'payment_method',
            'items',
            'payment',
            'kvkk_confirmed',
        ]
        extra_kwargs = {
            'payment_method': {'default': 'card'},
            'country': {'default': 'Türkiye'},
            'company': {'required': False, 'allow_blank': True},
            'notes': {'required': False, 'allow_blank': True},
        }

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        payment_data = attrs.get('payment', {})
        method = payment_data.get('method') or attrs.get('payment_method') or 'card'
        if method == 'card':
            required_fields = ['card_holder', 'card_number', 'expiry', 'cvv']
            missing = [field for field in required_fields if not payment_data.get(field)]
            if missing:
                raise serializers.ValidationError(
                    {'payment': 'Kart ile ödeme için kart bilgilerini eksiksiz doldurmalısın.'}
                )
        if not attrs.get('kvkk_confirmed'):
            raise serializers.ValidationError({'kvkk_confirmed': 'KVKK onayını işaretlemelisin.'})
        if not attrs.get('items'):
            raise serializers.ValidationError({'items': 'Sepetinde en az bir ürün bulunmalı.'})
        return attrs

    def create(self, validated_data: dict[str, Any]) -> Order:
        request = self.context.get('request')
        user = getattr(request, 'user', None)
        items_data = validated_data.pop('items')
        payment_data = validated_data.pop('payment')
        validated_data.pop('kvkk_confirmed', None)

        with transaction.atomic():
            order = self._build_order(validated_data, user)
            subtotal = 0
            order_items: list[OrderItem] = []

            for item in items_data:
                try:
                    product = (
                        Product.objects.select_for_update()
                        .select_related('category')
                        .get(pk=item['product_id'])
                    )
                except Product.DoesNotExist as exc:  # pragma: no cover - defensive
                    raise serializers.ValidationError(
                        {'items': 'Seçilen ürünlerden biri bulunamadı.'}
                    ) from exc
                quantity = item['quantity']
                if quantity > product.stock:
                    raise serializers.ValidationError(
                        {'items': f"{product.name} için yeterli stok bulunmuyor."}
                    )

                line_total = product.price * quantity
                subtotal += line_total

                order_item = OrderItem(
                    order=order,
                    product=product,
                    product_name=product.name,
                    product_slug=product.slug,
                    quantity=quantity,
                    unit_price=product.price,
                    line_total=line_total,
                    currency=product.currency,
                    variant_name=item.get('variant_name', '') or '',
                )
                order_items.append(order_item)
                product.stock -= quantity
                product.save(update_fields=['stock'])

            discount = (
                int((Decimal(subtotal) * DISCOUNT_RATE).quantize(Decimal('1')))
                if subtotal >= DISCOUNT_THRESHOLD
                else 0
            )
            delivery_fee = 0 if subtotal == 0 else DELIVERY_FEE
            total = subtotal - discount + delivery_fee

            order.subtotal = subtotal
            order.discount = discount
            order.delivery_fee = delivery_fee
            order.total = total
            method = payment_data.get('method', order.payment_method)
            order.payment_method = method
            if method == 'transfer':
                order.payment_status = Order.PaymentStatus.PENDING
                order.status = Order.Status.PENDING
                payment_status = PaymentRecord.Status.PENDING
            else:
                order.payment_status = Order.PaymentStatus.AUTHORIZED
                order.status = Order.Status.PAID
                payment_status = PaymentRecord.Status.SUCCESS
            order.currency = 'TRY'
            order.estimated_delivery = timezone.now().date() + timedelta(days=3)
            order.save()

            OrderItem.objects.bulk_create(order_items)

            PaymentRecord.objects.create(
                order=order,
                provider='aurora-pay',
                method=order.payment_method,
                amount=total,
                currency='TRY',
                status=payment_status,
                transaction_id=PaymentRecord.generate_transaction_id(),
                card_holder=payment_data.get('card_holder', ''),
                card_last4=(payment_data.get('card_number') or '')[-4:],
                card_expiry=payment_data.get('expiry', ''),
                raw_response={'simulated': True},
            )

        return order

    def _build_order(self, data: dict[str, Any], user) -> Order:
        order = Order(
            user=user if user and user.is_authenticated else None,
            **data,
        )
        return order

    def to_representation(self, instance: Order) -> dict[str, Any]:
        return OrderDetailSerializer(instance, context=self.context).data