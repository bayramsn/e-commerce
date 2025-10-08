<template>
  <div class="max-w-6xl mx-auto px-4 sm:px-6 py-12 space-y-10">
    <header class="space-y-3">
      <p class="text-sm font-semibold uppercase tracking-[0.35em] text-brand">Ürün Kataloğu</p>
      <h1 class="text-3xl font-semibold text-slate-900">Aurora koleksiyonu keşfet</h1>
      <p class="text-sm text-slate-500">Yüzlerce ürün arasından tarzına ve ihtiyacına uygun çözümleri bul.</p>
    </header>

    <section class="flex flex-wrap items-center gap-4 rounded-3xl border border-slate-100 bg-white p-6 shadow-sm">
      <div class="flex-1 min-w-[220px]">
        <label class="block text-xs font-medium uppercase tracking-widest text-slate-500">Arama</label>
        <input
          v-model="search"
          type="search"
          placeholder="Tasarımlar, kategori veya özellik ara"
          class="mt-2 w-full rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-sm transition focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/20"
        >
      </div>
      <div class="flex-1 min-w-[180px]">
        <label class="block text-xs font-medium uppercase tracking-widest text-slate-500">Kategori</label>
        <select
          v-model="category"
          class="mt-2 w-full rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-sm transition focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/20"
        >
          <option value="all">Tümü</option>
          <option
            v-for="categoryOption in categories"
            :key="categoryOption.id"
            :value="categoryOption.id"
          >
            {{ categoryOption.label }}
          </option>
        </select>
      </div>
      <div class="w-full sm:w-auto">
        <label class="block text-xs font-medium uppercase tracking-widest text-slate-500">Sırala</label>
        <div class="mt-2 flex gap-2">
          <button
            v-for="option in sortOptions"
            :key="option.value"
            type="button"
            class="rounded-full border px-4 py-2 text-xs font-semibold transition"
            :class="option.value === sort ? 'border-slate-900 bg-slate-900 text-white' : 'border-slate-200 text-slate-600 hover:border-slate-300'"
            @click="sort = option.value"
          >
            {{ option.label }}
          </button>
        </div>
      </div>
    </section>

    <section v-if="filteredProducts.length" class="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
      <ProductCard v-for="product in filteredProducts" :key="product.id" :product="product" />
    </section>
    <div v-else class="rounded-3xl border border-dashed border-slate-200 bg-white p-12 text-center">
      <Icon name="ph:infinity-duotone" class="mx-auto size-12 text-slate-300" />
      <h2 class="mt-4 text-xl font-semibold text-slate-900">Aradığın kriterlere uygun ürün bulamadık</h2>
      <p class="mt-2 text-sm text-slate-500">Filtreleri sıfırlayarak yeniden dene. Yeni koleksiyonlar her hafta ekleniyor.</p>
      <button
        type="button"
        class="mt-6 inline-flex items-center gap-2 rounded-full border border-slate-200 px-5 py-2.5 text-sm font-semibold text-slate-600 transition hover:border-slate-300"
        @click="resetFilters"
      >
        Filtreleri temizle
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import ProductCard from '~/components/ProductCard.vue'
import { useProductSearch, useProductCategories } from '~/composables/useProducts'
import type { ProductCategory } from '~/types/product'

const route = useRoute()
const router = useRouter()
const { search, category, sort, filtered } = useProductSearch()
const categories = useProductCategories()
const filteredProducts = computed(() => filtered.value)

const sortOptions = [
  { value: 'featured', label: 'Öne Çıkanlar' },
  { value: 'price-asc', label: 'Önce uygun fiyat' },
  { value: 'price-desc', label: 'Önce premium' }
] as const

const syncFromRoute = () => {
  if (typeof route.query.search === 'string') search.value = route.query.search
  if (typeof route.query.category === 'string') category.value = route.query.category as ProductCategory | 'all'
  if (typeof route.query.sort === 'string') sort.value = route.query.sort as typeof sortOptions[number]['value']
}

const syncToRoute = () => {
  router.replace({
    query: {
      search: search.value || undefined,
      category: category.value !== 'all' ? category.value : undefined,
      sort: sort.value !== 'featured' ? sort.value : undefined
    }
  })
}

const resetFilters = () => {
  search.value = ''
  category.value = 'all'
  sort.value = 'featured'
  syncToRoute()
}

watch(() => route.query, syncFromRoute, { immediate: true })
watch([search, category, sort], syncToRoute)
</script>
