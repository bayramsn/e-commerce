import { computed, ref, toValue, watch, type MaybeRef } from 'vue'
import type { Product, ProductCategory, ProductCategoryEntry } from '~/types/product'

export type PaginatedResponse<T> = {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}

export const normalizeListResponse = <T>(payload: T[] | PaginatedResponse<T> | null | undefined): T[] => {
  if (!payload) return []
  if (Array.isArray(payload)) return payload
  return payload.results ?? []
}

const currencyFormatter = new Intl.NumberFormat('tr-TR', {
  style: 'currency',
  currency: 'TRY',
  maximumFractionDigits: 0
})

const useProductsAsyncData = () => {
  const config = useRuntimeConfig()
  return useAsyncData<Product[]>(
    'catalog:products',
    async () => {
      const response = await $fetch<Product[] | PaginatedResponse<Product>>(
        `${config.public.apiBase}/products/?page_size=100`
      )
      return normalizeListResponse(response)
    },
    { default: () => [], server: false }
  )
}

const useCategoriesAsyncData = () => {
  const config = useRuntimeConfig()
  return useAsyncData<ProductCategoryEntry[]>(
    'catalog:categories',
    async () => {
      const response = await $fetch<ProductCategoryEntry[] | PaginatedResponse<ProductCategoryEntry>>(
        `${config.public.apiBase}/categories/?page_size=100`
      )
      return normalizeListResponse(response)
    },
    { default: () => [], server: false }
  )
}

export const useProductCurrency = () => currencyFormatter

export const useAllProducts = () => {
  const state = useProductsAsyncData()
  const products = computed<Product[]>(() => state.data.value ?? [])
  return {
    products,
    pending: state.pending,
    error: state.error,
    refresh: state.refresh,
    raw: state.data
  }
}

export const useProductCategories = () => {
  const state = useCategoriesAsyncData()
  return computed<ProductCategoryEntry[]>(() => state.data.value ?? [])
}

export const useProductBySlug = (slug: MaybeRef<string>) => {
  const config = useRuntimeConfig()
  const slugRef = computed(() => toValue(slug))

  const state = useAsyncData<Product | null>(
    () => `catalog:product:${slugRef.value}`,
    () => $fetch<Product>(`${config.public.apiBase}/products/${slugRef.value}/`),
    {
      default: () => null,
      server: false,
      watch: [slugRef]
    }
  )

  // keep the shared product list in sync when details are fetched
  const { products, raw } = useAllProducts()
  watch(
    () => state.data.value,
    (product) => {
      if (!product) return
      const list = raw.value ?? []
      const index = list.findIndex((item) => item.id === product.id)
      if (index === -1) {
        raw.value = [...list, product]
      } else {
        const next = [...list]
        next[index] = product
        raw.value = next
      }
    },
    { immediate: true }
  )

  return {
    product: computed(() => state.data.value),
    pending: state.pending,
    error: state.error,
    refresh: state.refresh
  }
}

export const useFeaturedProducts = (limit = 4) => {
  const { products } = useAllProducts()
  return computed(() => products.value.filter((product) => product.featured).slice(0, limit))
}

export const useProductSearch = () => {
  const { products, refresh, pending, error } = useAllProducts()
  const search = ref('')
  const category = ref<ProductCategory | 'all'>('all')
  const sort = ref<'featured' | 'price-asc' | 'price-desc'>('featured')

  const filtered = computed<Product[]>(() => {
    const normalized = search.value.trim().toLowerCase()

    let result = products.value.filter((product: Product) => {
      const matchesCategory = category.value === 'all' || product.category === category.value
      const matchesSearch =
        !normalized ||
        product.name.toLowerCase().includes(normalized) ||
        product.tags.some((tag: string) => tag.toLowerCase().includes(normalized))

      return matchesCategory && matchesSearch
    })

    if (sort.value === 'price-asc') {
      result = [...result].sort((a, b) => a.price - b.price)
    } else if (sort.value === 'price-desc') {
      result = [...result].sort((a, b) => b.price - a.price)
    } else {
      result = [...result].sort((a, b) => Number(b.featured) - Number(a.featured))
    }

    return result
  })

  return { search, category, sort, filtered, refresh, pending, error }
}

export const formatProductPrice = (product: Product) => currencyFormatter.format(product.price)
