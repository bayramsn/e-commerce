<template>
  <article
    class="group glass-panel flex h-full flex-col overflow-hidden rounded-3xl transition hover:-translate-y-1 hover:bg-white/14"
  >
    <NuxtLink :to="`/products/${product.slug}`" class="relative block aspect-[4/3] overflow-hidden">
      <img :src="product.images[0]" :alt="product.name" class="h-full w-full object-cover transition duration-500 group-hover:scale-105">
      <span
        v-if="product.featured"
        class="absolute left-4 top-4 rounded-full bg-brand/80 px-3 py-1 text-xs font-semibold text-emerald-950"
      >
        Favori
      </span>
    </NuxtLink>
    <div class="flex flex-1 flex-col gap-4 p-5">
      <div>
        <div class="flex items-center justify-between text-xs font-semibold uppercase tracking-wide text-brand-light">
          <span>{{ categoryLabel }}</span>
          <div class="inline-flex items-center gap-1 text-amber-500">
            <Icon name="ph:star-duotone" class="size-4" />
            {{ product.rating.toFixed(1) }}
          </div>
        </div>
        <NuxtLink :to="`/products/${product.slug}`" class="mt-2 text-lg font-semibold text-white">
          {{ product.name }}
        </NuxtLink>
        <p class="mt-2 text-sm text-mint-soft">{{ product.shortDescription }}</p>
      </div>
      <div class="mt-auto flex items-center justify-between">
        <span class="text-lg font-semibold text-brand-light">{{ price }}</span>
        <button
          type="button"
          class="inline-flex items-center gap-2 rounded-full bg-brand px-4 py-2 text-sm font-semibold text-emerald-950 transition hover:bg-brand-light"
          @click="addToCart"
        >
          <Icon name="ph:shopping-cart-simple-duotone" class="size-4" />
          Sepete Ekle
        </button>
      </div>
    </div>
  </article>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { formatProductPrice } from '~/composables/useProducts'
import type { Product } from '~/types/product'
import { useCartStore } from '~/stores/cart'

const props = defineProps<{ product: Product }>()

const price = computed(() => formatProductPrice(props.product))
const categoryLabel = computed(() => props.product.categoryLabel ?? 'Aurora')

const cartStore = useCartStore()
const addToCart = () => cartStore.addItem(props.product, 1)
</script>
