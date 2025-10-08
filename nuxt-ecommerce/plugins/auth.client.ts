import { useAuthStore } from '~/stores/auth'

export default defineNuxtPlugin(() => {
  const auth = useAuthStore()
  auth.hydrateFromStorage()
  if (auth.accessToken && !auth.user) {
    void auth.fetchProfile()
  }
})
