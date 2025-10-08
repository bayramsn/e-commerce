import { defineStore } from 'pinia'
import type { Product } from '~/types/product'

export interface CartItem {
  product: Product
  quantity: number
}

const DELIVERY_FEE = 79
const DISCOUNT_THRESHOLD = 5000
const DISCOUNT_RATE = 0.08

export const useCartStore = defineStore('cart', {
  state: () => ({
    items: [] as CartItem[]
  }),
  getters: {
    detailedItems: (state) =>
      state.items.map((item) => ({
        ...item,
        lineTotal: item.product.price * item.quantity
      })),
    subtotal(): number {
      return this.detailedItems.reduce((total, item) => total + item.lineTotal, 0)
    },
    discount(): number {
      return this.subtotal >= DISCOUNT_THRESHOLD ? this.subtotal * DISCOUNT_RATE : 0
    },
    deliveryFee(): number {
      return this.subtotal === 0 ? 0 : DELIVERY_FEE
    },
    total(): number {
      return this.subtotal - this.discount + this.deliveryFee
    },
    totalItems(): number {
      return this.items.reduce((total, item) => total + item.quantity, 0)
    }
  },
  actions: {
    addItem(product: Product, quantity = 1) {
      const existing = this.items.find((item) => item.product.id === product.id)
      const capped = Math.min(quantity, product.stock)
      if (existing) {
        existing.quantity = Math.min(existing.quantity + capped, product.stock)
        existing.product = product
      } else {
        this.items.push({ product, quantity: capped })
      }
    },
    updateQuantity(productId: number, quantity: number) {
      const item = this.items.find((cartItem) => cartItem.product.id === productId)
      if (!item) return
      const capped = Math.min(Math.max(quantity, 0), item.product.stock)
      if (capped <= 0) {
        this.removeItem(productId)
      } else {
        item.quantity = capped
      }
    },
    removeItem(productId: number) {
      this.items = this.items.filter((item) => item.product.id !== productId)
    },
    clear() {
      this.items = []
    }
  }
})
