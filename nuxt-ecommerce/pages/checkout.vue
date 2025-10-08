<template>
  <div class="max-w-6xl mx-auto px-4 sm:px-6 py-12 space-y-10">
    <header class="space-y-3">
      <p class="text-sm font-semibold uppercase tracking-[0.35em] text-brand">Ödeme</p>
      <h1 class="text-3xl font-semibold text-slate-900">Siparişini birkaç adımda tamamla</h1>
      <p class="text-sm text-slate-500">Güvenli ödeme altyapımız ile bilgilerin korunur. Teslimat bilgilerini eksiksiz doldurduğundan emin ol.</p>
    </header>

    <div v-if="cartItems.length" class="grid gap-8 lg:grid-cols-[minmax(0,1fr)_360px]">
      <form class="space-y-6" @submit.prevent="onSubmit">
        <section class="rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
          <h2 class="text-xl font-semibold text-slate-900">Teslimat Bilgileri</h2>
          <div class="mt-6 grid gap-5 sm:grid-cols-2">
            <InputField v-model="form.firstName" label="Ad" autocomplete="given-name" required />
            <InputField v-model="form.lastName" label="Soyad" autocomplete="family-name" required />
            <InputField v-model="form.email" label="E-posta" type="email" autocomplete="email" required />
            <InputField v-model="form.phone" label="Telefon" type="tel" autocomplete="tel" required />
          </div>
          <div class="mt-5 grid gap-5">
            <InputField v-model="form.address" label="Adres" autocomplete="street-address" required />
            <div class="grid gap-5 sm:grid-cols-2">
              <InputField v-model="form.city" label="Şehir" autocomplete="address-level2" required />
              <InputField v-model="form.district" label="İlçe" autocomplete="address-level3" required />
            </div>
            <div class="grid gap-5 sm:grid-cols-3">
              <InputField v-model="form.postalCode" label="Posta Kodu" autocomplete="postal-code" required />
              <InputField v-model="form.country" label="Ülke" autocomplete="country-name" required />
              <InputField v-model="form.company" label="Şirket (opsiyonel)" />
            </div>
            <label class="flex flex-col gap-2 text-sm text-slate-600">
              <span class="text-xs font-semibold uppercase tracking-[0.3em] text-slate-500">Teslimat Notu (opsiyonel)</span>
              <textarea
                v-model="form.notes"
                rows="3"
                placeholder="Teslimat için özel bir notun varsa buraya yazabilirsin."
                class="rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-sm transition focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/20"
              />
            </label>
          </div>
        </section>

        <section class="rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
          <h2 class="text-xl font-semibold text-slate-900">Ödeme Yöntemi</h2>
          <div class="mt-6 space-y-4">
            <label class="flex items-center justify-between gap-4 rounded-2xl border border-slate-200 px-5 py-4">
              <div class="flex items-center gap-3">
                <input v-model="form.paymentMethod" type="radio" value="card" class="size-4 text-brand focus:ring-brand">
                <div>
                  <p class="text-sm font-semibold">Kredi/Banka Kartı</p>
                  <p class="text-xs text-slate-500">Visa, MasterCard ve Troy destekli.</p>
                </div>
              </div>
              <Icon name="ph:credit-card-duotone" class="size-5 text-brand" />
            </label>
            <label class="flex items-center justify-between gap-4 rounded-2xl border border-slate-200 px-5 py-4">
              <div class="flex items-center gap-3">
                <input v-model="form.paymentMethod" type="radio" value="transfer" class="size-4 text-brand focus:ring-brand">
                <div>
                  <p class="text-sm font-semibold">Havale &amp; EFT</p>
                  <p class="text-xs text-slate-500">Ödeme talimatı e-posta ile gönderilir.</p>
                </div>
              </div>
              <Icon name="ph:bank-duotone" class="size-5 text-brand" />
            </label>
          </div>
          <div v-if="form.paymentMethod === 'card'" class="mt-6 grid gap-5 sm:grid-cols-2">
            <InputField v-model="form.cardHolder" label="Kart Üzerindeki İsim" autocomplete="cc-name" :required="paymentRequiresCard" />
            <InputField v-model="form.cardNumber" label="Kart Numarası" autocomplete="cc-number" :required="paymentRequiresCard" />
            <InputField v-model="form.expiry" label="Son Kullanma" autocomplete="cc-exp" :required="paymentRequiresCard" />
            <InputField v-model="form.cvv" label="CVV" autocomplete="cc-csc" :required="paymentRequiresCard" />
          </div>
        </section>

        <div v-if="errorMessage" class="rounded-xl border border-rose-100 bg-rose-50 px-4 py-3 text-sm text-rose-600">
          {{ errorMessage }}
        </div>

        <section class="flex items-center justify-between rounded-3xl border border-slate-100 bg-white p-6 shadow-sm">
          <label class="inline-flex items-center gap-3 text-sm text-slate-600">
            <input v-model="form.acceptsKvkk" type="checkbox" class="size-4 text-brand focus:ring-brand">
            KVKK ve mesafeli satış sözleşmesini okudum, onaylıyorum.
          </label>
          <button
            type="submit"
            class="inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-white hover:bg-brand-dark disabled:cursor-not-allowed disabled:opacity-60"
            :disabled="!canSubmit || isSubmitting"
          >
            Siparişi Onayla
            <Icon name="ph:arrow-right-duotone" class="size-4" />
          </button>
        </section>
      </form>

      <aside class="space-y-6 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
        <h2 class="text-xl font-semibold text-slate-900">Sipariş Özeti</h2>
        <ul class="space-y-4">
          <li v-for="item in cartItems" :key="item.product.id" class="flex items-center gap-4">
            <NuxtLink :to="`/products/${item.product.slug}`" class="block aspect-square w-20 overflow-hidden rounded-2xl border border-slate-100">
              <img :src="item.product.images[0]" :alt="item.product.name" class="h-full w-full object-cover">
            </NuxtLink>
            <div class="flex-1">
              <p class="text-sm font-semibold text-slate-900">{{ item.product.name }}</p>
              <p class="text-xs text-slate-500">Adet: {{ item.quantity }}</p>
            </div>
            <p class="text-sm font-semibold text-slate-700">{{ currency.format(item.lineTotal) }}</p>
          </li>
        </ul>
        <div class="space-y-2 text-sm text-slate-600">
          <div class="flex justify-between">
            <span>Ara toplam</span>
            <span>{{ currency.format(subtotal) }}</span>
          </div>
          <div class="flex justify-between">
            <span>İndirim</span>
            <span class="text-emerald-600">-{{ currency.format(discount) }}</span>
          </div>
          <div class="flex justify-between">
            <span>Gönderim</span>
            <span>{{ deliveryFee === 0 ? 'Ücretsiz' : currency.format(deliveryFee) }}</span>
          </div>
        </div>
        <div class="flex justify-between border-t border-dashed border-slate-200 pt-4 text-lg font-semibold text-slate-900">
          <span>Genel toplam</span>
          <span>{{ currency.format(total) }}</span>
        </div>
        <p class="text-xs text-slate-400">Siparişini onaylayarak Aurora kullanım koşullarını kabul etmiş olursun.</p>
      </aside>
    </div>

    <div v-else class="rounded-3xl border border-dashed border-slate-200 bg-white p-16 text-center">
      <Icon name="ph:bag-simple-duotone" class="mx-auto size-14 text-slate-300" />
      <h2 class="mt-4 text-2xl font-semibold text-slate-900">Sepetinde ürün bulunmuyor</h2>
      <p class="mt-2 text-sm text-slate-500">Ödeme yapmadan önce en az bir ürün seçmelisin.</p>
      <NuxtLink to="/products" class="mt-6 inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-sm font-semibold text-white">
        Ürünlere geri dön
      </NuxtLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, reactive, ref, watch } from 'vue'
import { useRouter } from '#imports'
import InputField from '~/components/form/InputField.vue'
import { useCartStore } from '~/stores/cart'
import { useProductCurrency } from '~/composables/useProducts'
import { useAuthStore } from '~/stores/auth'
import { useOrderStore } from '~/stores/order'
import type { CheckoutPayload } from '~/types/order'
import authMiddleware from '~/middleware/auth'

definePageMeta({
  middleware: [authMiddleware]
})

const router = useRouter()
const cart = useCartStore()
const orderStore = useOrderStore()
const auth = useAuthStore()
const currency = useProductCurrency()

const cartItems = computed(() => cart.detailedItems)
const subtotal = computed(() => cart.subtotal)
const discount = computed(() => cart.discount)
const deliveryFee = computed(() => cart.deliveryFee)
const total = computed(() => cart.total)

const form = reactive({
  firstName: auth.user?.first_name ?? '',
  lastName: auth.user?.last_name ?? '',
  email: auth.user?.email ?? '',
  phone: '',
  address: '',
  city: '',
  district: '',
  postalCode: '',
  country: 'Türkiye',
  company: '',
  notes: '',
  paymentMethod: 'card',
  cardHolder: '',
  cardNumber: '',
  expiry: '',
  cvv: '',
  acceptsKvkk: false
})

const localError = ref<string | null>(null)
const paymentRequiresCard = computed(() => form.paymentMethod === 'card')
const isSubmitting = computed(() => orderStore.creating)
const errorMessage = computed(() => localError.value || orderStore.error)

const canSubmit = computed(() => {
  const baseFilled =
    Boolean(
      form.firstName &&
        form.lastName &&
        form.email &&
        form.phone &&
        form.address &&
        form.city &&
        form.district &&
        form.postalCode &&
        form.acceptsKvkk
    ) && cartItems.value.length > 0
  const cardValid = !paymentRequiresCard.value || Boolean(form.cardHolder && form.cardNumber && form.expiry && form.cvv)
  return baseFilled && cardValid
})

watch(
  () => auth.user,
  (user) => {
    if (!user) return
    form.firstName = user.first_name ?? ''
    form.lastName = user.last_name ?? ''
    form.email = user.email
  },
  { immediate: true }
)

watch(
  () => form.paymentMethod,
  (method) => {
    if (method !== 'card') {
      form.cardHolder = ''
      form.cardNumber = ''
      form.expiry = ''
      form.cvv = ''
    }
  }
)

watch(
  () => form.cardNumber,
  (value) => {
    if (!paymentRequiresCard.value) return
    const digits = value.replace(/\D/g, '').slice(0, 16)
    const formatted = digits.replace(/(.{4})/g, '$1 ').trim()
    if (formatted !== value) {
      form.cardNumber = formatted
    }
  }
)

watch(
  () => form.expiry,
  (value) => {
    if (!paymentRequiresCard.value) return
    const digits = value.replace(/\D/g, '').slice(0, 4)
    if (digits.length <= 2) {
      if (digits !== value) form.expiry = digits
      return
    }
    const formatted = `${digits.slice(0, 2)}/${digits.slice(2)}`
    if (formatted !== value) {
      form.expiry = formatted
    }
  }
)

watch(
  () => form.cvv,
  (value) => {
    if (!paymentRequiresCard.value) return
    const digits = value.replace(/\D/g, '').slice(0, 4)
    if (digits !== value) {
      form.cvv = digits
    }
  }
)

const buildPayload = (): CheckoutPayload => {
  const items = cartItems.value.map((item) => ({
    product_id: item.product.id,
    quantity: item.quantity,
    variant_name: item.product.variants?.[0]?.name ?? ''
  }))

  const sanitizedCardNumber = form.cardNumber.replace(/\s+/g, '')

  return {
    first_name: form.firstName.trim(),
    last_name: form.lastName.trim(),
    email: form.email.trim(),
    phone: form.phone.trim(),
    address: form.address.trim(),
    city: form.city.trim(),
    district: form.district.trim(),
    postal_code: form.postalCode.trim(),
    country: form.country.trim(),
    company: form.company.trim(),
    notes: form.notes.trim(),
    payment_method: form.paymentMethod as CheckoutPayload['payment_method'],
    items,
    payment: {
      method: form.paymentMethod as CheckoutPayload['payment']['method'],
      card_holder: paymentRequiresCard.value ? form.cardHolder.trim() : undefined,
      card_number: paymentRequiresCard.value ? sanitizedCardNumber : undefined,
      expiry: paymentRequiresCard.value ? form.expiry.trim() : undefined,
      cvv: paymentRequiresCard.value ? form.cvv.trim() : undefined
    },
    kvkk_confirmed: form.acceptsKvkk
  }
}

const onSubmit = async () => {
  if (isSubmitting.value) return
  localError.value = null

  if (!canSubmit.value) {
    localError.value = 'Lütfen gerekli alanları doldur.'
    return
  }

  const payload = buildPayload()

  if (!payload.items.length) {
    localError.value = 'Sepetin boş görünüyor.'
    return
  }

  try {
    const order = await orderStore.createOrder(payload)
    await router.push({ path: '/checkout/success', query: { order: order.public_id } })
  } catch (error) {
    console.error('Order creation failed', error)
    localError.value = orderStore.error ?? 'Sipariş oluşturulamadı. Lütfen tekrar dene.'
  }
}
</script>
