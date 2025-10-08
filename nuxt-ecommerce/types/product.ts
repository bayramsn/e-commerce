export interface ProductVariant {
  id: number
  name: string
  price: number
  stock: number
}

export interface ProductReview {
  id: string
  author: string
  rating: number
  comment: string
  date: string
}

export interface Product {
  id: number
  name: string
  slug: string
  price: number
  currency: string
  shortDescription: string
  description: string
  category: 'decor' | 'tech' | 'lifestyle' | 'fashion'
  categoryLabel?: string
  tags: string[]
  featured: boolean
  stock: number
  rating: number
  reviews: ProductReview[]
  images: string[]
  variants?: ProductVariant[]
}

export type ProductCategory = Product['category']

export interface ProductCategoryEntry {
  id: ProductCategory | string
  label: string
}
