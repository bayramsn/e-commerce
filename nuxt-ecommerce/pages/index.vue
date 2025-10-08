<template>
  <div class="space-y-20 pb-20">
    <HeroSection />

    <section class="max-w-6xl mx-auto px-4 sm:px-6">
      <div class="flex flex-wrap items-center justify-between gap-4">
        <h2 class="text-2xl font-semibold text-slate-900">Kategorilere Göz At</h2>
        <p class="text-sm text-slate-500">Her biri özenle seçilmiş koleksiyonlardan favorini bul.</p>
      </div>
      <div class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        <NuxtLink
          v-for="category in categories"
          :key="category.id"
          :to="{ path: '/products', query: { category: category.id } }"
          class="group relative overflow-hidden rounded-2xl border border-white/15 bg-white/5 p-6 text-mint-muted shadow-lg shadow-emerald-950/20 backdrop-blur-xl transition hover:-translate-y-1 hover:bg-white/10 hover:text-white"
        >
          <div class="flex items-center justify-between">
            <h3 class="text-lg font-semibold text-white">{{ category.label }}</h3>
            <Icon name="ph:arrow-up-right-duotone" class="size-5 text-brand-light transition group-hover:translate-x-1 group-hover:-translate-y-1" />
          </div>
          <p class="mt-3 text-sm text-mint-soft">{{ categoryDescriptions[category.id] }}</p>
        </NuxtLink>
      </div>
    </section>

    <section class="max-w-6xl mx-auto px-4 sm:px-6 space-y-12">
      <ProductGrid title="Öne Çıkanlar" subtitle="Aurora küratörlerinin favori seçimleri" :products="featuredProducts">
        <template #actions>
          <NuxtLink to="/products" class="inline-flex items-center gap-2 text-sm font-semibold text-brand hover:text-brand-dark">
            Tüm ürünleri gör
            <Icon name="ph:arrow-right-duotone" class="size-4" />
          </NuxtLink>
        </template>
      </ProductGrid>

      <div class="rounded-3xl border border-white/10 bg-white/5 p-8 text-mint-muted shadow-xl shadow-emerald-950/30 backdrop-blur-xl">
        <div class="flex flex-col gap-6 md:flex-row md:items-center md:justify-between">
          <div>
            <p class="text-xs font-semibold uppercase tracking-[0.35em] text-brand-light">Aurora Club</p>
            <h3 class="mt-2 text-2xl font-semibold text-white">Üyelere özel %15 indirim fırsatı</h3>
            <p class="mt-2 text-sm text-mint-soft">Yeni sezon ürünlerinde ilk alışverişin için davet kodu: <strong class="text-brand-light">AURORA15</strong></p>
          </div>
          <NuxtLink to="/collections" class="inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-emerald-950 shadow-lg shadow-brand/40 transition hover:-translate-y-0.5 hover:bg-brand-light">
            Üyelik oluştur
            <Icon name="ph:user-plus-duotone" class="size-4" />
          </NuxtLink>
        </div>
      </div>

      <ProductGrid
        title="Trend Seçimler"
        subtitle="Topluluğumuzun en çok beğendiği ürünler"
        :products="trendingProducts"
      />
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import HeroSection from '~/components/HeroSection.vue'
import ProductGrid from '~/components/ProductGrid.vue'
import { useAllProducts, useProductCategories } from '~/composables/useProducts'
import type { Product } from '~/types/product'

const { products: allProducts } = useAllProducts()
const categories = useProductCategories()

const featuredProducts = computed(() =>
  allProducts.value.filter((product: Product) => product.featured).slice(0, 4)
)

const trendingProducts = computed(() =>
  [...allProducts.value].sort((a: Product, b: Product) => b.rating - a.rating).slice(0, 3)
)

const categoryDescriptions: Record<string, string> = {
  decor: 'Dokular ve doğal formlarla evini dönüştür.',
  tech: 'Akıllı teknolojilerle yaşamını kolaylaştır.',
  lifestyle: 'Günlük rutinine dinginlik kat.',
  fashion: 'Şehir temposuna uyumlu çağdaş parçalar.'
}
</script>
