import type { Product } from '~/types/product'

// Legacy placeholder module kept for backward compatibility.
// Real data is now provided by the Django REST API.

export const products: Product[] = []

export const categories: Array<{ id: string; label: string }> = []
