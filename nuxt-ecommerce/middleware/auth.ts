import { navigateTo } from '#imports'
import { useAuthStore } from '~/stores/auth'

export default defineNuxtRouteMiddleware(async (to) => {
  if (import.meta.server) return
  const auth = useAuthStore()
  if (!auth.isAuthenticated) {
    const redirect = to.fullPath && to.fullPath !== '/' ? to.fullPath : null
    return navigateTo({
      path: '/auth/login',
      query: redirect ? { redirect } : undefined
    })
  }
})
