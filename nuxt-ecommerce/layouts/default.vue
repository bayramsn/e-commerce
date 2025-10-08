<template>
  <div class="text-mint-muted">
    <header class="sticky top-0 z-50 border-b border-white/10 bg-emerald-950/60 backdrop-blur-xl shadow-lg shadow-emerald-900/20">
      <div class="mx-auto flex max-w-7xl items-center justify-between gap-6 px-4 py-4 sm:px-6">
        <NuxtLink to="/" class="group inline-flex items-center gap-2 text-xl font-semibold text-white">
          <span class="grid size-10 place-items-center rounded-full bg-white/10 text-brand-light transition group-hover:scale-110">
            <Icon name="ph:bag-duotone" class="size-5" />
          </span>
          <span class="tracking-tight">{{ siteName }}</span>
        </NuxtLink>
        <nav class="hidden items-center gap-6 text-sm font-medium text-mint-soft md:flex">
          <NuxtLink to="/products" class="transition hover:text-brand-light">Ürünler</NuxtLink>
          <NuxtLink to="/collections" class="transition hover:text-brand-light">Koleksiyonlar</NuxtLink>
          <NuxtLink to="/story" class="transition hover:text-brand-light">Hikayemiz</NuxtLink>
          <NuxtLink to="/support" class="transition hover:text-brand-light">Destek</NuxtLink>
        </nav>
        <div class="flex items-center gap-4">
          <SearchBar class="hidden lg:block" />
          <div v-if="isAuthenticated" ref="accountRef" class="relative hidden lg:block">
            <button
              type="button"
              class="inline-flex items-center gap-3 rounded-full border border-white/20 bg-white/10 px-3 py-1.5 text-sm font-medium text-white shadow-lg shadow-emerald-900/30 transition hover:bg-white/15"
              @click="toggleAccountMenu"
            >
              <span class="grid size-8 place-items-center rounded-full bg-brand/20 text-xs font-semibold uppercase text-white">
                {{ userInitials }}
              </span>
              <span class="text-left">
                <span class="block text-xs text-mint-soft">Merhaba</span>
                <span class="block text-sm font-semibold text-white">{{ greetingName }}</span>
              </span>
              <Icon name="ph:caret-down-duotone" class="size-4 text-mint-soft" />
            </button>
            <div
              v-if="accountMenuOpen"
              class="glass-panel absolute right-0 mt-2 w-56 rounded-2xl p-4 text-sm"
            >
              <p class="text-xs text-mint-soft">Hesabın</p>
              <p class="mt-1 text-sm font-semibold text-white">{{ user?.email }}</p>
              <div class="mt-4 flex flex-col gap-2">
                <NuxtLink
                  to="/checkout"
                  class="inline-flex items-center gap-2 rounded-xl bg-brand/20 px-3 py-2 font-semibold text-white transition hover:bg-brand/30"
                  @click="closeAccountMenu"
                >
                  <Icon name="ph:bag-simple-duotone" class="size-4" />
                  Siparişlerim
                </NuxtLink>
                <button
                  type="button"
                  class="inline-flex items-center gap-2 rounded-xl border border-white/20 px-3 py-2 font-semibold text-mint-muted transition hover:bg-white/10"
                  @click="onLogout"
                >
                  <Icon name="ph:sign-out-duotone" class="size-4" />
                  Çıkış yap
                </button>
              </div>
            </div>
          </div>
          <div v-else class="hidden items-center gap-3 lg:flex">
            <NuxtLink to="/auth/login" class="text-sm font-semibold text-mint-muted transition hover:text-white">
              Giriş yap
            </NuxtLink>
            <NuxtLink
              to="/auth/register"
              class="inline-flex items-center gap-2 rounded-full bg-brand px-4 py-2 text-sm font-semibold text-emerald-950 shadow-lg shadow-brand/30 transition hover:-translate-y-0.5"
            >
              Üye ol
            </NuxtLink>
          </div>
          <NuxtLink to="/cart" class="relative inline-flex items-center justify-center">
            <span class="sr-only">Sepeti aç</span>
            <Icon name="ph:shopping-cart-simple-duotone" class="size-6 text-mint-muted transition hover:text-white" />
            <span v-if="itemCount" class="absolute -top-2 -right-2 rounded-full bg-brand px-2 py-0.5 text-xs font-semibold text-emerald-950">
              {{ itemCount }}
            </span>
          </NuxtLink>
          <NuxtLink
            v-if="!isAuthenticated"
            to="/auth/login"
            class="inline-flex size-10 items-center justify-center rounded-full border border-white/20 text-mint-muted lg:hidden"
          >
            <Icon name="ph:user-circle-duotone" class="size-5" />
          </NuxtLink>
          <button
            v-else
            type="button"
            class="inline-flex size-10 items-center justify-center rounded-full border border-white/20 text-mint-muted lg:hidden"
            @click="onLogout"
          >
            <Icon name="ph:sign-out-duotone" class="size-5" />
            <span class="sr-only">Çıkış yap</span>
          </button>
          <button type="button" class="inline-flex size-10 items-center justify-center rounded-full border border-white/20 bg-white/10 text-white lg:hidden">
            <Icon name="ph:list-duotone" class="size-5" />
          </button>
        </div>
      </div>
    </header>

    <main>
      <slot />
    </main>

    <footer class="mt-24 border-t border-white/10 bg-emerald-950/60 py-12 text-mint-soft">
      <div class="mx-auto grid max-w-7xl gap-10 px-4 sm:px-6 md:grid-cols-4">
        <div class="space-y-4">
          <NuxtLink to="/" class="text-lg font-semibold text-white">{{ siteName }}</NuxtLink>
          <p class="text-sm leading-relaxed text-mint-soft">
            Aurora Market, modern tasarım ürünlerini seçkin bir alışveriş deneyimi ile buluşturur.
          </p>
        </div>
        <div>
          <h3 class="text-sm font-semibold uppercase tracking-widest text-mint-muted">Keşfet</h3>
          <ul class="mt-4 space-y-2 text-sm text-mint-soft">
            <li><NuxtLink to="/products" class="hover:text-white">Yeni Gelenler</NuxtLink></li>
            <li><NuxtLink to="/products?category=decor" class="hover:text-white">Dekorasyon</NuxtLink></li>
            <li><NuxtLink to="/products?category=tech" class="hover:text-white">Teknoloji</NuxtLink></li>
            <li><NuxtLink to="/story" class="hover:text-white">Marka Hikayesi</NuxtLink></li>
          </ul>
        </div>
        <div>
          <h3 class="text-sm font-semibold uppercase tracking-widest text-mint-muted">Destek</h3>
          <ul class="mt-4 space-y-2 text-sm text-mint-soft">
            <li><NuxtLink to="/support" class="hover:text-white">Sık Sorulan Sorular</NuxtLink></li>
            <li><NuxtLink to="/support#kargo" class="hover:text-white">Kargo &amp; Teslimat</NuxtLink></li>
            <li><NuxtLink to="/support#iade" class="hover:text-white">İade &amp; Değişim</NuxtLink></li>
            <li><NuxtLink to="/contact" class="hover:text-white">Bize Ulaşın</NuxtLink></li>
          </ul>
        </div>
        <div>
          <h3 class="text-sm font-semibold uppercase tracking-widest text-mint-muted">Bülten</h3>
          <p class="mt-4 text-sm text-mint-soft">Kampanyalarımızdan ve yeni koleksiyonlardan ilk sen haberdar ol.</p>
          <form class="mt-4 flex gap-2" @submit.prevent="subscribe">
            <input
              v-model="email"
              type="email"
              required
              placeholder="E-posta adresin"
              class="flex-1 rounded-xl border border-white/20 bg-white/10 px-3 py-2 text-sm text-white placeholder:text-mint-soft focus:border-brand focus:outline-none"
            />
            <button
              type="submit"
              class="rounded-xl bg-brand px-4 py-2 text-sm font-semibold text-emerald-950 transition hover:bg-brand-light"
            >
              Abone Ol
            </button>
          </form>
          <p v-if="subscribed" class="mt-2 text-xs text-brand-light">Aramıza hoş geldin! 💫</p>
        </div>
      </div>
      <div class="border-t border-white/10 py-6 text-center text-xs text-mint-soft/80">
        © {{ currentYear }} Aurora Market. Tüm hakları saklıdır.
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onClickOutside } from '@vueuse/core'
import { storeToRefs } from 'pinia'
import { useRuntimeConfig } from 'nuxt/app'
import { useCartStore } from '~/stores/cart'
import { useAuthStore } from '~/stores/auth'

const siteName = useRuntimeConfig().public.siteName
const cartStore = useCartStore()
const itemCount = computed(() => cartStore.totalItems)
const currentYear = new Date().getFullYear()
const email = ref('')
const subscribed = ref(false)

const authStore = useAuthStore()
const { user } = storeToRefs(authStore)
const isAuthenticated = computed(() => authStore.isAuthenticated)
const greetingName = computed(() => {
  if (!user.value) return ''
  return user.value.first_name || user.value.email.split('@')[0]
})
const userInitials = computed(() => {
  const current = user.value
  if (!current) return 'AU'
  const parts = [current.first_name, current.last_name].filter(
    (part): part is string => Boolean(part && part.trim())
  )
  const initials = parts
    .map((part) => part.charAt(0).toUpperCase())
    .join('')
  return initials || current.email.slice(0, 2).toUpperCase()
})
const accountMenuOpen = ref(false)
const accountRef = ref<HTMLElement | null>(null)

const toggleAccountMenu = () => {
  accountMenuOpen.value = !accountMenuOpen.value
}

const closeAccountMenu = () => {
  accountMenuOpen.value = false
}

const onLogout = async () => {
  closeAccountMenu()
  await authStore.logout()
}

if (import.meta.client) {
  onClickOutside(accountRef, () => {
    accountMenuOpen.value = false
  })
}

const subscribe = () => {
  if (!email.value) return
  subscribed.value = true
  setTimeout(() => {
    subscribed.value = false
    email.value = ''
  }, 4000)
}
</script>

<style scoped>
main {
  min-height: 75vh;
}
</style>
