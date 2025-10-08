import { defineStore } from 'pinia'
import { useRuntimeConfig, navigateTo } from '#imports'
import type { AuthResponse, AuthTokens, AuthUser, LoginPayload, RegisterPayload } from '~/types/user'

const STORAGE_KEY = 'aurora:auth'

interface AuthState {
  user: AuthUser | null
  accessToken: string | null
  refreshToken: string | null
  loading: boolean
  error: string | null
}

export const useAuthStore = defineStore('auth', {
  state: (): AuthState => ({
    user: null,
    accessToken: null,
    refreshToken: null,
    loading: false,
    error: null
  }),
  getters: {
    isAuthenticated: (state) => Boolean(state.accessToken && state.user)
  },
  actions: {
  hydrateFromStorage(): void {
      if (import.meta.server) return
      const raw = window.localStorage.getItem(STORAGE_KEY)
      if (!raw) return
      try {
        const parsed = JSON.parse(raw) as Partial<AuthState>
        this.user = parsed.user ?? null
        this.accessToken = parsed.accessToken ?? null
        this.refreshToken = parsed.refreshToken ?? null
      } catch (error) {
        console.warn('Auth storage parse error', error)
        window.localStorage.removeItem(STORAGE_KEY)
      }
    },
  persist(): void {
      if (import.meta.server) return
      if (!this.accessToken || !this.refreshToken || !this.user) {
        window.localStorage.removeItem(STORAGE_KEY)
        return
      }
      window.localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({
          user: this.user,
          accessToken: this.accessToken,
          refreshToken: this.refreshToken
        })
      )
    },
  clearSession(): void {
      this.user = null
      this.accessToken = null
      this.refreshToken = null
      this.error = null
      if (import.meta.client) {
        window.localStorage.removeItem(STORAGE_KEY)
      }
    },
    async login(payload: LoginPayload, options: { redirectTo?: string | null } = {}): Promise<void> {
      this.error = null
      this.loading = true
      const config = useRuntimeConfig()
      try {
        const data = await $fetch<AuthResponse>(`${config.public.apiBase}/auth/login/`, {
          method: 'POST',
          body: {
            username: payload.email,
            password: payload.password
          }
        })
        this.setSession(data)
        const target = options.redirectTo ?? '/'
        if (options.redirectTo !== null && import.meta.client) {
          await navigateTo(target)
        }
      } catch (error) {
        const message = extractErrorMessage(error) ?? 'Giriş yapılamadı. Bilgilerini kontrol et.'
        this.error = message
        throw error
      } finally {
        this.loading = false
      }
    },
  async register(payload: RegisterPayload): Promise<void> {
      this.error = null
      this.loading = true
      const config = useRuntimeConfig()
      try {
        await $fetch<AuthUser>(`${config.public.apiBase}/auth/register/`, {
          method: 'POST',
          body: payload
        })
        await this.login(
          { email: payload.email, password: payload.password },
          { redirectTo: '/' }
        )
      } catch (error) {
        const message = extractErrorMessage(error) ?? 'Üyelik oluşturulamadı. Lütfen tekrar dene.'
        this.error = message
        throw error
      } finally {
        this.loading = false
      }
    },
  async refreshTokens(): Promise<string | null> {
      if (!this.refreshToken) return null
      const config = useRuntimeConfig()
      try {
        const data = await $fetch<AuthTokens>(`${config.public.apiBase}/auth/refresh/`, {
          method: 'POST',
          body: { refresh: this.refreshToken }
        })
        this.accessToken = data.access
        if (data.refresh) {
          this.refreshToken = data.refresh
        }
        this.persist()
        return this.accessToken
      } catch (error) {
        this.clearSession()
        return null
      }
    },
  async fetchProfile(): Promise<AuthUser | null> {
      if (!this.accessToken) return null
      const config = useRuntimeConfig()
      try {
        const user = await $fetch<AuthUser>(`${config.public.apiBase}/auth/me/`, {
          headers: {
            Authorization: `Bearer ${this.accessToken}`
          }
        })
        this.user = user
        this.persist()
        return user
      } catch (error) {
        const statusCode = (error as { statusCode?: number }).statusCode
        if (statusCode === 401) {
          const access = await this.refreshTokens()
          if (!access) return null
          return this.fetchProfile()
        }
        throw error
      }
    },
  async logout(): Promise<void> {
      this.clearSession()
      if (import.meta.client) {
        await navigateTo('/')
      }
    },
  setSession(data: AuthResponse): void {
      this.accessToken = data.access
      this.refreshToken = data.refresh
      this.user = data.user
      this.persist()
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
