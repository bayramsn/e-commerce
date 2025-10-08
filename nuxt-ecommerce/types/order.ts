export type PaymentMethod = 'card' | 'transfer'

export interface CheckoutItemPayload {
  product_id: number
  quantity: number
  variant_name?: string
}

export interface CheckoutPaymentPayload {
  method: PaymentMethod
  card_holder?: string
  card_number?: string
  expiry?: string
  cvv?: string
}

export interface CheckoutPayload {
  first_name: string
  last_name: string
  email: string
  phone: string
  address: string
  city: string
  district: string
  postal_code: string
  country: string
  company?: string
  notes?: string
  payment_method: PaymentMethod
  items: CheckoutItemPayload[]
  payment: CheckoutPaymentPayload
  kvkk_confirmed: boolean
}

export interface OrderItemSummary {
  product_name: string
  product_slug: string
  quantity: number
  unit_price: number
  line_total: number
  currency: string
  variant_name: string
}

export interface PaymentSummary {
  provider: string
  method: PaymentMethod
  amount: number
  currency: string
  status: 'success' | 'pending' | 'failed'
  transaction_id: string
  card_holder: string
  card_last4: string
  card_expiry: string
  processed_at: string
}

export interface OrderSummary {
  public_id: string
  reference: string
  status: string
  payment_status: string
  payment_method: PaymentMethod
  estimated_delivery: string
  subtotal: number
  discount: number
  delivery_fee: number
  total: number
  currency: string
  first_name: string
  last_name: string
  email: string
  phone: string
  address: string
  city: string
  district: string
  postal_code: string
  country: string
  company: string
  notes: string
  created_at: string
  items: OrderItemSummary[]
  payment: PaymentSummary
}
