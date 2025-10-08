from __future__ import annotations

from django.contrib import admin

from .models import Order, OrderItem, PaymentRecord


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        'product_name',
        'product_slug',
        'quantity',
        'unit_price',
        'line_total',
        'currency',
        'variant_name',
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'reference',
        'public_id',
        'email',
        'total',
        'status',
        'payment_status',
        'created_at',
    )
    list_filter = ('status', 'payment_status', 'payment_method', 'created_at')
    search_fields = ('reference', 'public_id', 'email', 'phone')
    readonly_fields = (
        'public_id',
        'reference',
        'subtotal',
        'discount',
        'delivery_fee',
        'total',
        'created_at',
        'updated_at',
        'estimated_delivery',
    )
    inlines = [OrderItemInline]


@admin.register(PaymentRecord)
class PaymentRecordAdmin(admin.ModelAdmin):
    list_display = (
        'order',
        'provider',
        'method',
        'amount',
        'currency',
        'status',
        'transaction_id',
        'processed_at',
    )
    list_filter = ('status', 'provider', 'processed_at')
    search_fields = ('transaction_id', 'order__reference', 'order__public_id')
    readonly_fields = (
        'order',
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
        'raw_response',
    )
