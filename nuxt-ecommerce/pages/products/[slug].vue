<template>
  <div v-if="product" class="max-w-6xl mx-auto px-4 sm:px-6 py-12 space-y-12">
    <nav class="text-xs text-slate-500">
      <NuxtLink to="/" class="hover:text-brand">Ana Sayfa</NuxtLink>
      <span class="mx-2">/</span>
      <NuxtLink to="/products" class="hover:text-brand">Ürünler</NuxtLink>
      <span class="mx-2">/</span>
      <span class="text-slate-400">{{ product.name }}</span>
    </nav>

    <div class="grid gap-10 lg:grid-cols-[1.15fr_1fr]">
      <div class="space-y-4">
        <div class="aspect-[4/3] overflow-hidden rounded-3xl border border-slate-200 bg-white">
          <img :src="activeImage" :alt="product.name" class="h-full w-full object-cover">
        </div>
        <div class="grid grid-cols-4 gap-3">
          <button
            v-for="(image, index) in product.images"
            :key="image"
            type="button"
            class="overflow-hidden rounded-2xl border"
            :class="index === activeIndex ? 'border-slate-900' : 'border-slate-200'
            "
            @click="setActive(index)"
          >
            <img :src="image" :alt="`${product.name} görsel ${index + 1}`" class="h-24 w-full object-cover">
          </button>
        </div>
      </div>

      <div class="space-y-6 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
        <p class="text-xs font-semibold uppercase tracking-[0.35em] text-brand">{{ categoryLabel }}</p>
        <h1 class="text-3xl font-semibold text-slate-900">{{ product.name }}</h1>
        <div class="flex items-center gap-2 text-sm text-amber-500">
          <Icon name="ph:star-duotone" class="size-5" />
          <span class="font-semibold">{{ product.rating.toFixed(1) }}</span>
          <span class="text-slate-400">({{ product.reviews.length }} değerlendirme)</span>
        </div>
        <p class="text-slate-600">{{ product.description }}</p>

        <div class="rounded-2xl bg-slate-50 p-4">
          <div class="text-3xl font-semibold text-slate-900">{{ price }}</div>
          <p class="text-xs uppercase tracking-[0.35em] text-slate-400">KDV ve vergiler dahildir.</p>
        </div>

        <div class="space-y-3 text-sm text-slate-600">
          <div class="flex items-center gap-2">
            <Icon name="ph:truck-duotone" class="size-5 text-brand" />
            <span>48 saat içinde ücretsiz kargo</span>
          </div>
          <div class="flex items-center gap-2">
            <Icon name="ph:arrows-clockwise-duotone" class="size-5 text-brand" />
            <span>30 gün ücretsiz iade</span>
          </div>
          <div class="flex items-center gap-2">
            <Icon name="ph:shield-check-duotone" class="size-5 text-brand" />
            <span>2 yıl Aurora garantisi</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center gap-4">
          <div class="flex items-center rounded-full border border-slate-200">
            <button type="button" class="px-3 py-2 text-lg" @click="decrement">-</button>
            <input
              v-model.number="quantity"
              type="number"
              min="1"
              :max="product.stock"
              class="w-14 border-x border-slate-200 bg-white text-center text-sm"
            >
            <button type="button" class="px-3 py-2 text-lg" @click="increment">+</button>
          </div>
          <button
            type="button"
            class="inline-flex items-center gap-2 rounded-full bg-slate-900 px-6 py-3 text-sm font-semibold text-white hover:bg-brand"
            @click="addToCart"
          >
            <Icon name="ph:shopping-cart-simple-duotone" class="size-4" />
            Sepete Ekle
          </button>
          <button type="button" class="inline-flex items-center gap-2 rounded-full border border-slate-200 px-6 py-3 text-sm font-semibold text-slate-600 hover:border-slate-300">
            <Icon name="ph:bookmark-simple-duotone" class="size-4" />
            Favoriye ekle
          </button>
        </div>

        <p class="text-xs text-slate-400">Stokta {{ product.stock }} adet kaldı.</p>
      </div>
    </div>

    <section class="grid gap-8 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm md:grid-cols-[1fr_0.6fr]">
      <div>
        <h2 class="text-xl font-semibold text-slate-900">Ürün Detayları</h2>
        <ul class="mt-4 space-y-3 text-sm text-slate-600">
          <li v-for="tag in product.tags" :key="tag" class="flex items-start gap-2">
            <Icon name="ph:check-circle-duotone" class="mt-1 size-4 text-brand" />
            <span>{{ tag }}</span>
          </li>
        </ul>
      </div>
      <div>
        <h2 class="text-xl font-semibold text-slate-900">Bakım &amp; Malzeme</h2>
        <p class="mt-4 text-sm text-slate-600">
          Ürünlerimiz sürdürülebilir yöntemlerle elde edilen doğal malzemeler kullanılarak üretilir. Uzun ömürlü kullanım için kuru bezle temizle, doğrudan güneş ışığından uzak tut.
        </p>
      </div>
    </section>

    <section class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-xl font-semibold text-slate-900">Müşteri Yorumları</h2>
        <span class="rounded-full bg-slate-900 px-3 py-1 text-xs font-semibold text-white">
          Ortalama {{ product.rating.toFixed(1) }} / 5
        </span>
      </div>
      <div v-if="product.reviews.length" class="grid gap-4 md:grid-cols-2">
        <article v-for="review in product.reviews" :key="review.id" class="rounded-2xl border border-slate-100 bg-white p-6 shadow-sm">
          <div class="flex items-center justify-between">
            <div>
              <p class="font-semibold text-slate-900">{{ review.author }}</p>
              <p class="text-xs text-slate-400">{{ formattedDate(review.date) }}</p>
            </div>
            <div class="flex items-center gap-1 text-amber-500">
              <Icon name="ph:star-duotone" class="size-4" />
              {{ review.rating.toFixed(1) }}
            </div>
          </div>
          <p class="mt-4 text-sm text-slate-600">{{ review.comment }}</p>
        </article>
      </div>
      <div v-else class="rounded-2xl border border-dashed border-slate-200 p-6 text-center text-sm text-slate-500">
        İlk yorumu sen yaz!
      </div>
    </section>
  </div>
  <div v-else class="max-w-3xl mx-auto px-4 sm:px-6 py-24 text-center">
    <Icon name="ph:warning-octagon-duotone" class="mx-auto size-14 text-slate-300" />
    <h1 class="mt-4 text-2xl font-semibold text-slate-900">Ürün bulunamadı</h1>
    <p class="mt-2 text-sm text-slate-500">Aradığın ürün kaldırılmış olabilir veya sayfa taşınmış olabilir.</p>
    <NuxtLink to="/products" class="mt-6 inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-white">
      Ürünlere geri dön
    </NuxtLink>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useProductBySlug, formatProductPrice } from '~/composables/useProducts'
import { useCartStore } from '~/stores/cart'

const route = useRoute()
const slug = computed(() => route.params.slug as string)
const { product } = useProductBySlug(slug)
const cartStore = useCartStore()

const categoryLabel = computed(() => product.value?.categoryLabel ?? 'Aurora')
const price = computed(() => (product.value ? formatProductPrice(product.value) : ''))
const quantity = ref(1)
const activeIndex = ref(0)
const activeImage = computed(() => product.value?.images?.[activeIndex.value] ?? '')

const setActive = (index: number) => {
  activeIndex.value = index
}

const increment = () => {
  if (!product.value) return
  quantity.value = Math.min(quantity.value + 1, product.value.stock)
}

const decrement = () => {
  quantity.value = Math.max(quantity.value - 1, 1)
}

const addToCart = () => {
  if (!product.value) return
  cartStore.addItem(product.value, quantity.value)
}

const formattedDate = (date: string) => new Date(date).toLocaleDateString('tr-TR')

watch(
  slug,
  () => {
    activeIndex.value = 0
    quantity.value = 1
  }
)
</script>
