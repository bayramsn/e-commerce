import { defineStore } from 'pinia'
import { useRuntimeConfig } from '#imports'
import { useAuthStore } from '~/stores/auth'
import { useCartStore } from '~/stores/cart'
import type { CheckoutPayload, OrderSummary } from '~/types/order'

interface OrderState {
  lastOrder: OrderSummary | null
  creating: boolean
  error: string | null
}

export const useOrderStore = defineStore('order', {
  state: (): OrderState => ({
    lastOrder: null,
    creating: false,
    error: null
  }),
  actions: {
    clearLastOrder(): void {
      this.lastOrder = null
    },
    setError(message: string | null): void {
      this.error = message
    },
    async createOrder(payload: CheckoutPayload): Promise<OrderSummary> {
      if (payload.items.length === 0) {
        throw new Error('Sepet boş.')
      }

      const auth = useAuthStore()
      const cart = useCartStore()
      const config = useRuntimeConfig()
      this.creating = true
      this.error = null

      try {
        const request = () =>
          $fetch<OrderSummary>(`${config.public.apiBase}/orders/`, {
            method: 'POST',
            body: payload,
            headers: this.buildAuthHeaders(auth.accessToken)
          })
        const order = await this.requestWithAuthRetry(auth, request)
        this.lastOrder = order
        cart.clear()
        return order
      } catch (error) {
        const message = extractErrorMessage(error) ?? 'Sipariş oluşturulamadı. Lütfen tekrar dene.'
        this.error = message
        throw error
      } finally {
        this.creating = false
      }
    },
    async fetchOrder(publicId: string): Promise<OrderSummary> {
      const auth = useAuthStore()
      const config = useRuntimeConfig()
      this.creating = true
      this.error = null

      try {
        const request = () =>
          $fetch<OrderSummary>(`${config.public.apiBase}/orders/${publicId}/`, {
            headers: this.buildAuthHeaders(auth.accessToken)
          })
        const order = await this.requestWithAuthRetry(auth, request)
        this.lastOrder = order
        return order
      } catch (error) {
        const message = extractErrorMessage(error) ?? 'Sipariş bilgileri alınamadı.'
        this.error = message
        throw error
      } finally {
        this.creating = false
      }
    },
    buildAuthHeaders(token: string | null): Record<string, string> {
      if (!token) return {}
      return { Authorization: `Bearer ${token}` }
    },
    async requestWithAuthRetry<T>(
      auth: ReturnType<typeof useAuthStore>,
      request: () => Promise<T>
    ): Promise<T> {
      try {
        return await request()
      } catch (error) {
        if (extractStatusCode(error) === 401) {
          const access = await auth.refreshTokens()
          if (access) {
            return request()
          }
          auth.clearSession()
        }
        throw error
      }
    }
  }
})

function extractErrorMessage(error: unknown): string | null {
  if (!error || typeof error !== 'object') return null
  const maybe = error as { data?: Record<string, unknown>; message?: string }
  if (typeof maybe.message === 'string') return maybe.message
  if (maybe.data && typeof maybe.data === 'object') {
    const detail = maybe.data.detail
    if (typeof detail === 'string') return detail
    const firstValue = Object.values(maybe.data)[0]
    if (Array.isArray(firstValue) && typeof firstValue[0] === 'string') {
      return firstValue[0]
    }
  }
  return null
}

function extractStatusCode(error: unknown): number | null {
  if (!error || typeof error !== 'object') return null
  const maybe = error as { statusCode?: number; response?: { status?: number } }
  if (typeof maybe.statusCode === 'number') return maybe.statusCode
  if (maybe.response && typeof maybe.response.status === 'number') {
    return maybe.response.status
  }
  return null
}
