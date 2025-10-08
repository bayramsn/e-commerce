<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 py-16">
    <div v-if="order" class="space-y-10">
      <header class="rounded-3xl border border-emerald-100 bg-emerald-50/70 p-10 text-center shadow-sm">
        <div class="mx-auto flex size-16 items-center justify-center rounded-full bg-emerald-500/10 text-emerald-600">
          <Icon name="ph:check-circle-duotone" class="size-10" />
        </div>
        <h1 class="mt-6 text-3xl font-semibold text-slate-900">Siparişin başarıyla oluşturuldu!</h1>
        <p class="mt-2 text-sm text-slate-500">
          Referans numaran <span class="font-semibold text-slate-900">{{ order.reference }}</span>. Sipariş detaylarını aşağıda bulabilir, dilediğin zaman hesabım bölümünden görüntüleyebilirsin.
        </p>
      </header>

      <section class="grid gap-8 lg:grid-cols-[minmax(0,1fr)_320px]">
        <article class="space-y-6 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
          <div class="flex flex-col gap-2">
            <h2 class="text-xl font-semibold text-slate-900">Teslimat Özeti</h2>
            <p class="text-sm text-slate-500">
              {{ order.first_name }} {{ order.last_name }} · {{ order.phone }}<br>
              {{ order.address }}, {{ order.district }}, {{ order.city }} {{ order.postal_code }} · {{ order.country }}
            </p>
            <p v-if="order.notes" class="rounded-xl border border-amber-100 bg-amber-50 px-4 py-3 text-xs text-amber-700">
              <span class="font-semibold">Not:</span> {{ order.notes }}
            </p>
          </div>

          <div class="space-y-4">
            <h3 class="text-sm font-semibold uppercase tracking-[0.3em] text-slate-400">Ürünler</h3>
            <ul class="space-y-4">
              <li v-for="item in order.items" :key="item.product_slug" class="flex items-center justify-between rounded-2xl border border-slate-100 px-4 py-3">
                <div>
                  <p class="text-sm font-semibold text-slate-900">{{ item.product_name }}</p>
                  <p class="text-xs text-slate-500">Adet: {{ item.quantity }}</p>
                </div>
                <p class="text-sm font-semibold text-slate-700">{{ currency.format(item.line_total) }}</p>
              </li>
            </ul>
          </div>
        </article>

        <aside class="space-y-5 rounded-3xl border border-slate-100 bg-white p-8 shadow-sm">
          <h2 class="text-xl font-semibold text-slate-900">Sipariş Özeti</h2>
          <dl class="space-y-2 text-sm text-slate-600">
            <div class="flex justify-between"><dt>Ara toplam</dt><dd>{{ currency.format(order.subtotal) }}</dd></div>
            <div class="flex justify-between"><dt>İndirim</dt><dd class="text-emerald-600">-{{ currency.format(order.discount) }}</dd></div>
            <div class="flex justify-between"><dt>Gönderim</dt><dd>{{ order.delivery_fee === 0 ? 'Ücretsiz' : currency.format(order.delivery_fee) }}</dd></div>
          </dl>
          <div class="flex justify-between border-t border-dashed border-slate-200 pt-4 text-lg font-semibold text-slate-900">
            <span>Genel toplam</span>
            <span>{{ currency.format(order.total) }}</span>
          </div>
          <div class="rounded-2xl border border-slate-100 bg-slate-50 p-4 text-xs text-slate-500">
            <p class="font-semibold text-slate-700">Tahmini teslimat</p>
            <p>{{ deliveryDate }}</p>
            <p class="mt-3">Ödeme durumu: <span class="font-semibold text-slate-700">{{ paymentStatusLabel }}</span></p>
            <p class="mt-1 text-[11px]">İşlem no: {{ order.payment.transaction_id }}</p>
          </div>
          <div class="flex flex-col gap-3">
            <NuxtLink to="/products" class="inline-flex items-center justify-center gap-2 rounded-full bg-brand px-5 py-3 text-sm font-semibold text-white hover:bg-brand-dark">
              Alışverişe devam et
              <Icon name="ph:arrow-right-duotone" class="size-4" />
            </NuxtLink>
            <NuxtLink to="/" class="text-center text-sm font-semibold text-brand hover:text-brand-dark">Ana sayfaya dön</NuxtLink>
          </div>
        </aside>
      </section>
    </div>

    <div v-else class="flex flex-col items-center gap-6 rounded-3xl border border-dashed border-slate-200 bg-white p-20 text-center">
      <Icon name="ph:clock-duotone" class="size-12 text-slate-300 animate-pulse" />
      <p class="text-sm text-slate-500">Sipariş bilgilerin yükleniyor...</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from '#imports'
import { useOrderStore } from '~/stores/order'
import { useProductCurrency } from '~/composables/useProducts'
import authMiddleware from '~/middleware/auth'

definePageMeta({
  middleware: [authMiddleware]
})

const route = useRoute()
const router = useRouter()
const orderStore = useOrderStore()
const currency = useProductCurrency()

const order = computed(() => orderStore.lastOrder)
const paymentStatusLabel = computed(() => {
  if (!order.value) return ''
  if (order.value.payment.status === 'success') return 'Ödeme alındı'
  if (order.value.payment.status === 'pending') return 'Ödeme bekleniyor'
  return 'Ödeme başarısız'
})

const deliveryDate = computed(() => {
  if (!order.value) return ''
  try {
    return new Date(order.value.estimated_delivery).toLocaleDateString('tr-TR', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  } catch (error) {
    console.warn('Delivery date parse error', error)
    return order.value.estimated_delivery
  }
})

const ensureOrder = async () => {
  const publicId = typeof route.query.order === 'string' ? route.query.order : ''
  if (publicId) {
    if (!order.value || order.value.public_id !== publicId) {
      try {
        await orderStore.fetchOrder(publicId)
      } catch (error) {
        console.error('Failed to load order details', error)
        await router.push('/products')
      }
    }
  } else if (!order.value) {
    await router.push('/products')
  }
}

onMounted(() => {
  void ensureOrder()
})
</script>
