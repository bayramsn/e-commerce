<template>
  <div class="max-w-6xl mx-auto px-4 sm:px-6 py-16 space-y-16">
    <section class="text-center space-y-4">
      <Icon name="ph:globe-hemisphere-east-duotone" class="mx-auto size-16 text-brand" />
      <h1 class="text-3xl font-semibold text-slate-900">Aurora Koleksiyonları</h1>
      <p class="text-sm text-slate-500 max-w-2xl mx-auto">
        Farklı yaşam alanlarına ilham veren kürasyonlarımızı keşfet. Her koleksiyon, tasarımcılarımızın seçtiği öne çıkan parçalar ve kombin önerileriyle zenginleştirildi.
      </p>
    </section>

    <section v-if="entries.length" class="space-y-10">
      <article
        v-for="entry in entries"
        :key="entry.id"
        class="grid gap-8 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm md:grid-cols-[minmax(0,280px)_1fr]"
      >
        <div class="space-y-4">
          <p class="text-xs font-semibold uppercase tracking-[0.35em] text-brand">Koleksiyon</p>
          <h2 class="text-2xl font-semibold text-slate-900">{{ entry.label }}</h2>
          <p class="text-sm text-slate-500">{{ entry.description }}</p>
          <NuxtLink
            :to="{ path: '/products', query: { category: entry.id } }"
            class="inline-flex items-center gap-2 rounded-full border border-slate-200 px-4 py-2 text-sm font-semibold text-slate-600 hover:border-slate-300"
          >
            Koleksiyondaki ürünler
            <Icon name="ph:arrow-right-duotone" class="size-4" />
          </NuxtLink>
        </div>
        <div class="grid gap-4 sm:grid-cols-2">
          <NuxtLink
            v-for="product in entry.products"
            :key="product.id"
            :to="`/products/${product.slug}`"
            class="group relative overflow-hidden rounded-2xl border border-slate-100 bg-slate-50"
          >
            <img
              :src="product.images[0]"
              :alt="product.name"
              class="h-44 w-full object-cover transition duration-300 group-hover:scale-105"
            >
            <div class="absolute inset-x-0 bottom-0 space-y-1 bg-gradient-to-t from-slate-900/90 via-slate-900/60 to-transparent p-4 text-left">
              <p class="text-sm font-semibold text-white">{{ product.name }}</p>
              <p class="text-xs text-slate-200">{{ currency.format(product.price) }}</p>
            </div>
          </NuxtLink>
          <div
            v-if="entry.products.length === 0"
            class="flex h-full flex-col items-start justify-center rounded-2xl border border-dashed border-slate-200 bg-slate-50 p-6 text-left"
          >
            <Icon name="ph:sparkle-duotone" class="size-8 text-slate-300" />
            <p class="mt-4 text-sm font-semibold text-slate-700">Yeni koleksiyon hazırlanıyor</p>
            <p class="mt-2 text-xs text-slate-500">Bu kategoriye yakında yeni tasarımlar ekleyeceğiz.</p>
          </div>
        </div>
      </article>
    </section>

    <div v-else class="rounded-3xl border border-dashed border-slate-200 bg-white p-16 text-center">
      <Icon name="ph:sparkle-duotone" class="mx-auto size-14 text-slate-300" />
      <h2 class="mt-4 text-2xl font-semibold text-slate-900">Koleksiyonlar yükleniyor</h2>
      <p class="mt-2 text-sm text-slate-500">Kataloğumuzu hazırlarken biraz sabırlı ol. Ürün listesi kısa süre içinde hazır olacak.</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useAllProducts, useProductCategories, useProductCurrency } from '~/composables/useProducts'
import type { Product } from '~/types/product'

const categories = useProductCategories()
const { products } = useAllProducts()
const currency = useProductCurrency()

const categoryDescriptions: Record<string, string> = {
  decor: 'Minimal çizgiler ve doğal dokularla yaşam alanına yeni bir perspektif kat.',
  tech: 'Akıllı cihazlarla evini geleceğin konforuna taşı.',
  lifestyle: 'Wellness odaklı ürünlerle ritmini dengele.',
  fashion: 'Zamansız tasarımlarla gardırobuna seçkin parçalar ekle.'
}

const entries = computed(() =>
  (categories.value || []).map((category) => {
    const relatedProducts = (products.value || []).filter(
      (product: Product) => product.category === category.id
    )
    return {
      ...category,
      description: categoryDescriptions[category.id] ?? 'Aurora küratörlerinin özenle seçtiği parçaları keşfet.',
      products: relatedProducts.slice(0, 4)
    }
  })
)
</script>
