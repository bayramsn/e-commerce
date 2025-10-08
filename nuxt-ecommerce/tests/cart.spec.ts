import { beforeEach, describe, expect, it } from 'vitest'
import { createPinia, setActivePinia } from 'pinia'
import { useCartStore } from '~/stores/cart'
import type { Product } from '~/types/product'

const createProduct = (overrides: Partial<Product> = {}): Product => ({
  id: 1,
  name: 'Test Product',
  slug: 'test-product',
  price: 1000,
  currency: 'TRY',
  shortDescription: 'Kısa açıklama',
  description: 'Uzun açıklama',
  category: 'decor',
  tags: [],
  featured: false,
  stock: 5,
  rating: 4.5,
  reviews: [],
  images: [],
  variants: [],
  ...overrides
})

describe('Cart Store', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
  })

  it('adds items and caps quantity by stock', () => {
    const cart = useCartStore()
    const product = createProduct({ stock: 3 })

    cart.addItem(product, 2)
    cart.addItem(product, 5)

    expect(cart.items).toHaveLength(1)
  expect(cart.items[0]!.quantity).toBe(3)
  })

  it('updates quantities, removing items when quantity is zero or below', () => {
    const cart = useCartStore()
    const product = createProduct({ id: 2 })

    cart.addItem(product, 2)
    cart.updateQuantity(product.id, 4)
  expect(cart.items[0]!.quantity).toBe(4)

    cart.updateQuantity(product.id, 0)
    expect(cart.items).toHaveLength(0)
  })

  it('computes totals with delivery fee and discount', () => {
    const cart = useCartStore()
    const premiumProduct = createProduct({ id: 3, price: 6000, stock: 10 })

    cart.addItem(premiumProduct, 1)

    expect(cart.subtotal).toBe(6000)
    expect(cart.discount).toBeCloseTo(480)
    expect(cart.deliveryFee).toBe(79)
    expect(cart.total).toBeCloseTo(5599)
  })

  it('clears all items', () => {
    const cart = useCartStore()
    cart.addItem(createProduct({ id: 4 }), 1)
    cart.addItem(createProduct({ id: 5 }), 1)

    cart.clear()
    expect(cart.items).toHaveLength(0)
  })
})
