<template>
  <section class="space-y-6">
    <header class="flex flex-wrap items-end justify-between gap-4 text-mint-muted">
      <div>
        <h2 class="text-2xl font-semibold text-white">{{ title }}</h2>
        <p v-if="subtitle" class="text-sm text-mint-soft">{{ subtitle }}</p>
      </div>
      <slot name="actions" />
    </header>
    <div class="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
      <ProductCard v-for="product in products" :key="product.id" :product="product" />
    </div>
  </section>
</template>

<script setup lang="ts">
import type { Product } from '~/types/product'

withDefaults(
  defineProps<{
    title: string
    subtitle?: string
    products: Product[]
  }>(),
  {
    subtitle: ''
  }
)
</script>
