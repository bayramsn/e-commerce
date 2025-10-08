from __future__ import annotations

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('catalog', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('public_id', models.CharField(editable=False, max_length=26, unique=True)),
                ('reference', models.CharField(editable=False, max_length=18, unique=True)),
                ('email', models.EmailField(max_length=254)),
                ('first_name', models.CharField(max_length=120)),
                ('last_name', models.CharField(max_length=120)),
                ('phone', models.CharField(max_length=40)),
                ('address', models.CharField(max_length=300)),
                ('city', models.CharField(max_length=120)),
                ('district', models.CharField(max_length=120)),
                ('postal_code', models.CharField(max_length=20)),
                ('country', models.CharField(default='Türkiye', max_length=120)),
                ('company', models.CharField(blank=True, default='', max_length=180)),
                ('notes', models.TextField(blank=True, default='')),
                ('subtotal', models.PositiveIntegerField(default=0)),
                ('discount', models.PositiveIntegerField(default=0)),
                ('delivery_fee', models.PositiveIntegerField(default=0)),
                ('total', models.PositiveIntegerField(default=0)),
                ('currency', models.CharField(default='TRY', max_length=5)),
                (
                    'status',
                    models.CharField(
                        choices=[
                            ('pending', 'Ödeme Bekleniyor'),
                            ('paid', 'Ödeme Alındı'),
                            ('cancelled', 'İptal Edildi'),
                            ('fulfilled', 'Gönderildi'),
                        ],
                        default='pending',
                        max_length=20,
                    ),
                ),
                ('payment_method', models.CharField(default='card', max_length=20)),
                (
                    'payment_status',
                    models.CharField(
                        choices=[
                            ('pending', 'Beklemede'),
                            ('authorized', 'Onaylandı'),
                            ('declined', 'Reddedildi'),
                        ],
                        default='pending',
                        max_length=20,
                    ),
                ),
                ('estimated_delivery', models.DateField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                (
                    'user',
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name='orders',
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='OrderItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('product_name', models.CharField(max_length=200)),
                ('product_slug', models.SlugField(max_length=200)),
                ('quantity', models.PositiveIntegerField()),
                ('unit_price', models.PositiveIntegerField()),
                ('line_total', models.PositiveIntegerField()),
                ('currency', models.CharField(default='TRY', max_length=5)),
                ('variant_name', models.CharField(blank=True, default='', max_length=120)),
                (
                    'order',
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name='items',
                        to='orders.order',
                    ),
                ),
                (
                    'product',
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name='order_items',
                        to='catalog.product',
                    ),
                ),
            ],
            options={
                'ordering': ['product_name'],
            },
        ),
        migrations.CreateModel(
            name='PaymentRecord',
            fields=[
                (
                    'id',
                    models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
                ),
                ('provider', models.CharField(default='manual', max_length=40)),
                ('method', models.CharField(max_length=20)),
                ('amount', models.PositiveIntegerField()),
                ('currency', models.CharField(default='TRY', max_length=5)),
                (
                    'status',
                    models.CharField(
                        choices=[
                            ('success', 'Başarılı'),
                            ('pending', 'Beklemede'),
                            ('failed', 'Başarısız'),
                        ],
                        max_length=20,
                    ),
                ),
                ('transaction_id', models.CharField(max_length=64, unique=True)),
                ('card_holder', models.CharField(blank=True, default='', max_length=120)),
                ('card_last4', models.CharField(blank=True, default='', max_length=4)),
                ('card_expiry', models.CharField(blank=True, default='', max_length=7)),
                ('processed_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('raw_response', models.JSONField(blank=True, default=dict)),
                (
                    'order',
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name='payment',
                        to='orders.order',
                    ),
                ),
            ],
            options={
                'ordering': ['-processed_at'],
            },
        ),
    ]
