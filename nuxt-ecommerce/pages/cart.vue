<template>
  <div class="mx-auto max-w-6xl px-4 py-12 text-mint-muted sm:px-6">
    <header class="flex flex-wrap items-end justify-between gap-4">
      <div>
        <p class="text-sm font-semibold uppercase tracking-[0.35em] text-brand-light">Sepet</p>
        <h1 class="text-3xl font-semibold text-white">Alışverişini tamamlamaya hazır mısın?</h1>
        <p class="mt-2 text-sm text-mint-soft">Seçtiğin ürünleri kontrol et, ihtiyacın olmayanları kaldır ve hazırsan ödeme adımına geç.</p>
      </div>
      <NuxtLink
        v-if="cartItems.length"
        to="/products"
        class="inline-flex items-center gap-2 rounded-full border border-white/20 px-5 py-2 text-sm font-semibold text-white transition hover:border-brand hover:text-brand-light"
      >
        Alışverişe devam et
        <Icon name="ph:arrow-right-duotone" class="size-4" />
      </NuxtLink>
    </header>

    <div v-if="cartItems.length" class="mt-10 grid gap-8 lg:grid-cols-[minmax(0,1fr)_360px]">
      <div class="space-y-4">
        <article
          v-for="item in cartItems"
          :key="item.product.id"
          class="glass-panel flex flex-col gap-4 rounded-3xl p-6 sm:flex-row"
        >
          <NuxtLink
            :to="`/products/${item.product.slug}`"
            class="block aspect-square w-full max-w-32 overflow-hidden rounded-2xl border border-white/10"
          >
            <img :src="item.product.images[0]" :alt="item.product.name" class="h-full w-full object-cover">
          </NuxtLink>
          <div class="flex flex-1 flex-col justify-between gap-4">
            <div>
              <NuxtLink :to="`/products/${item.product.slug}`" class="text-lg font-semibold text-white">
                {{ item.product.name }}
              </NuxtLink>
              <p class="mt-1 text-sm text-mint-soft">{{ item.product.shortDescription }}</p>
              <p class="mt-2 text-sm font-semibold text-brand-light">{{ item.product.stock }} adet stokta</p>
            </div>
            <div class="flex flex-wrap items-center gap-4">
              <div class="flex items-center rounded-full border border-white/15 bg-white/5">
                <button type="button" class="px-3 py-2 text-lg text-white" @click="decrease(item.product.id)">-</button>
                <input
                  :value="item.quantity"
                  type="number"
                  min="1"
                  :max="item.product.stock"
                  class="w-14 border-x border-white/10 bg-transparent text-center text-sm text-white"
                  @input="updateQuantity(item.product.id, $event)"
                >
                <button type="button" class="px-3 py-2 text-lg text-white" @click="increase(item.product.id)">+</button>
              </div>
              <button
                type="button"
                class="inline-flex items-center gap-2 rounded-full border border-white/15 px-4 py-2 text-xs font-semibold text-mint-muted transition hover:border-brand hover:text-brand-light"
                @click="remove(item.product.id)"
              >
                <Icon name="ph:trash-simple-duotone" class="size-4" />
                Kaldır
              </button>
              <div class="ml-auto text-right">
                <p class="text-sm text-mint-soft">Ara toplam</p>
                <p class="text-lg font-semibold text-brand-light">{{ currency.format(item.lineTotal) }}</p>
              </div>
            </div>
          </div>
        </article>
      </div>

      <aside class="glass-panel-strong space-y-6 rounded-3xl p-8 text-mint-muted">
        <h2 class="text-xl font-semibold text-white">Sipariş Özeti</h2>
        <div class="space-y-3 text-sm">
          <div class="flex justify-between">
            <span>Ara toplam</span>
            <span>{{ currency.format(subtotal) }}</span>
          </div>
          <div class="flex justify-between">
            <span>İndirim</span>
            <span class="text-brand-light">-{{ currency.format(discount) }}</span>
          </div>
          <div class="flex justify-between">
            <span>Gönderim</span>
            <span>{{ deliveryFee === 0 ? 'Ücretsiz' : currency.format(deliveryFee) }}</span>
          </div>
        </div>
        <div class="flex justify-between border-t border-dashed border-white/15 pt-4 text-lg font-semibold text-white">
          <span>Genel toplam</span>
          <span>{{ currency.format(total) }}</span>
        </div>
        <NuxtLink
          v-if="isAuthenticated"
          to="/checkout"
          class="inline-flex w-full items-center justify-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-emerald-950 transition hover:bg-brand-light"
        >
          Ödemeye geç
          <Icon name="ph:arrow-right-duotone" class="size-4" />
        </NuxtLink>
        <NuxtLink
          v-else
          :to="{ path: '/auth/login', query: { redirect: '/checkout' } }"
          class="inline-flex w-full items-center justify-center gap-2 rounded-full border border-white/20 px-6 py-3 text-sm font-semibold text-mint-muted transition hover:border-brand hover:text-brand-light"
        >
          Giriş yap ve devam et
          <Icon name="ph:user-circle-duotone" class="size-4" />
        </NuxtLink>
        <p class="text-xs text-mint-soft">Ödeme adımında taksit seçenekleri ve teslimat detaylarını belirtebilirsin.</p>
      </aside>
    </div>

    <div class="glass-panel mt-12 rounded-3xl border border-dashed border-white/20 p-16 text-center" v-else>
      <Icon name="ph:shopping-bag-open-duotone" class="mx-auto size-14 text-mint-soft" />
      <h2 class="mt-4 text-2xl font-semibold text-white">Sepetin boş</h2>
      <p class="mt-2 text-sm text-mint-soft">Yeni sezon koleksiyonlarımızdan ilham al, favori ürünlerini sepete ekle.</p>
      <NuxtLink to="/products" class="mt-6 inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-emerald-950 shadow-brand/30">
        Ürünlere göz at
        <Icon name="ph:arrow-right-duotone" class="size-4" />
      </NuxtLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useCartStore } from '~/stores/cart'
import type { CartItem } from '~/stores/cart'
import { useProductCurrency } from '~/composables/useProducts'
import { useAuthStore } from '~/stores/auth'

const cart = useCartStore()
const cartItems = computed(() => cart.detailedItems)
const subtotal = computed(() => cart.subtotal)
const discount = computed(() => cart.discount)
const deliveryFee = computed(() => cart.deliveryFee)
const total = computed(() => cart.total)
const currency = useProductCurrency()
const auth = useAuthStore()
const isAuthenticated = computed(() => auth.isAuthenticated)

const decrease = (id: number) => cart.updateQuantity(id, Math.max(getQuantity(id) - 1, 1))
const increase = (id: number) => {
  const current = getQuantity(id)
  cart.updateQuantity(id, current + 1)
}

const updateQuantity = (id: number, event: Event) => {
  const target = event.target as HTMLInputElement
  const next = Number.parseInt(target.value, 10)
  if (Number.isNaN(next)) return
  cart.updateQuantity(id, Math.max(next, 1))
}

const remove = (id: number) => cart.removeItem(id)
const getQuantity = (id: number) =>
  cart.items.find((item: CartItem) => item.product.id === id)?.quantity ?? 1
</script>
