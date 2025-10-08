from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import Category, Product
from orders.models import Order


class OrderAPITests(APITestCase):
    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user(
            username='tester',
            email='tester@example.com',
            password='pass12345',
        )
        self.category = Category.objects.create(id='decor', label='Dekorasyon')
        self.product = Product.objects.create(
            name='Aurora Masa Lambası',
            slug='aurora-masa-lambasi',
            short_description='Minimal tasarımlı masa lambası',
            description='Sıcak ışık yayan modern bir masa lambası',
            category=self.category,
            price=1500,
            currency='TRY',
            featured=True,
            stock=10,
            rating=4.5,
        )

    def test_create_order_success(self) -> None:
        self.client.force_authenticate(self.user)
        payload = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'tester@example.com',
            'phone': '+905551112233',
            'address': 'Galata Kulesi Sokak No:5',
            'city': 'İstanbul',
            'district': 'Beyoğlu',
            'postal_code': '34000',
            'country': 'Türkiye',
            'company': '',
            'notes': 'Kapıya bırakın',
            'payment_method': 'card',
            'items': [
                {'product_id': self.product.id, 'quantity': 2}
            ],
            'payment': {
                'method': 'card',
                'card_holder': 'Test User',
                'card_number': '4242424242424242',
                'expiry': '12/30',
                'cvv': '123'
            },
            'kvkk_confirmed': True,
        }

        response = self.client.post('/api/orders/', payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.content)
        data = response.json()

        self.assertIn('public_id', data)
        self.assertEqual(data['total'], 3079)
        self.assertEqual(data['payment_method'], 'card')
        self.assertEqual(len(data['items']), 1)
        self.assertEqual(data['items'][0]['quantity'], 2)
        self.assertEqual(data['payment']['status'], 'success')

        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 8)

        order = Order.objects.get(reference=data['reference'])
        self.assertEqual(order.user, self.user)

    def test_create_order_insufficient_stock(self) -> None:
        self.client.force_authenticate(self.user)
        payload = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'tester@example.com',
            'phone': '+905551112233',
            'address': 'Galata Kulesi Sokak No:5',
            'city': 'İstanbul',
            'district': 'Beyoğlu',
            'postal_code': '34000',
            'country': 'Türkiye',
            'items': [
                {'product_id': self.product.id, 'quantity': 400}
            ],
            'payment_method': 'card',
            'payment': {
                'method': 'card',
                'card_holder': 'Test User',
                'card_number': '4242424242424242',
                'expiry': '12/30',
                'cvv': '123'
            },
            'kvkk_confirmed': True,
        }

        response = self.client.post('/api/orders/', payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('items', response.json())