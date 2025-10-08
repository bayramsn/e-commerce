<template>
  <div class="min-h-[70vh] bg-slate-50/60 py-16">
    <div class="mx-auto max-w-md rounded-3xl border border-slate-100 bg-white p-10 shadow-xl shadow-slate-200/30">
      <NuxtLink to="/" class="inline-flex items-center gap-2 text-sm font-semibold text-brand">
        <Icon name="ph:arrow-left-duotone" class="size-4" />
        Ana sayfaya dön
      </NuxtLink>
      <h1 class="mt-6 text-3xl font-semibold text-slate-900">Tekrar hoş geldin</h1>
      <p class="mt-2 text-sm text-slate-500">
        Aurora Market hesabına giriş yaparak sepete eklediğin ürünleri ve sipariş geçmişini görüntüleyebilirsin.
      </p>

      <form class="mt-8 space-y-5" @submit.prevent="onSubmit">
        <InputField v-model="form.email" label="E-posta" type="email" autocomplete="email" required />
        <InputField v-model="form.password" label="Şifre" type="password" autocomplete="current-password" required />

        <div v-if="errorMessage" class="rounded-xl border border-rose-100 bg-rose-50 px-4 py-3 text-sm text-rose-600">
          {{ errorMessage }}
        </div>

        <button
          type="submit"
          class="inline-flex w-full items-center justify-center gap-2 rounded-full bg-brand px-5 py-3 text-sm font-semibold text-white transition hover:bg-brand-dark disabled:cursor-not-allowed disabled:opacity-60"
          :disabled="isSubmitting"
        >
          <Icon v-if="isSubmitting" name="ph:spinner-gap-duotone" class="size-4 animate-spin" />
          Giriş yap
        </button>
      </form>

      <p class="mt-6 text-center text-sm text-slate-500">
        Hesabın yok mu?
        <NuxtLink to="/auth/register" class="font-semibold text-brand hover:text-brand-dark">
          Üyelik oluştur
        </NuxtLink>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, reactive } from 'vue'
import { useRoute } from 'vue-router'
import InputField from '~/components/form/InputField.vue'
import { useAuthStore } from '~/stores/auth'

const auth = useAuthStore()
const route = useRoute()

const form = reactive({
  email: '',
  password: ''
})

const isSubmitting = computed(() => auth.loading)
const errorMessage = computed(() => auth.error)
const redirectTo = computed(() => (typeof route.query.redirect === 'string' ? route.query.redirect : '/'))

const onSubmit = async () => {
  if (isSubmitting.value) return
  try {
    await auth.login({
      email: form.email.trim(),
      password: form.password
    }, {
      redirectTo: redirectTo.value || '/'
    })
  } catch (error) {
    console.error('Login failed', error)
  }
}
</script>
