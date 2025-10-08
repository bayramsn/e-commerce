<template>
  <div class="min-h-[70vh] bg-slate-50/60 py-16">
    <div class="mx-auto max-w-2xl rounded-3xl border border-slate-100 bg-white p-10 shadow-xl shadow-slate-200/30">
      <NuxtLink to="/" class="inline-flex items-center gap-2 text-sm font-semibold text-brand">
        <Icon name="ph:arrow-left-duotone" class="size-4" />
        Ana sayfaya dön
      </NuxtLink>
      <div class="mt-6 flex flex-col gap-3">
        <h1 class="text-3xl font-semibold text-slate-900">Aurora Club'a katıl</h1>
        <p class="text-sm text-slate-500">
          Üyelik oluşturduğunda favori listelerini kaydedebilir, özel kampanyalara daha erken erişebilir ve siparişlerini hızlıca takip edebilirsin.
        </p>
      </div>

      <form class="mt-8 grid gap-5 md:grid-cols-2" @submit.prevent="onSubmit">
        <InputField v-model="form.firstName" label="Ad" autocomplete="given-name" />
        <InputField v-model="form.lastName" label="Soyad" autocomplete="family-name" />
        <InputField v-model="form.email" label="E-posta" type="email" autocomplete="email" required />
        <InputField v-model="form.password" label="Şifre" type="password" autocomplete="new-password" required />
        <InputField v-model="form.passwordConfirm" label="Şifre (tekrar)" type="password" autocomplete="new-password" required />

        <div class="md:col-span-2">
          <label class="flex items-start gap-3 text-xs text-slate-500">
            <input v-model="form.agree" type="checkbox" class="mt-1 size-4 text-brand focus:ring-brand" required>
            <span>
              Üyelik sözleşmesini ve KVKK metnini okudum, Aurora Market'ten e-posta ve SMS almak istiyorum.
            </span>
          </label>
        </div>

        <div v-if="errorMessage" class="md:col-span-2 rounded-xl border border-rose-100 bg-rose-50 px-4 py-3 text-sm text-rose-600">
          {{ errorMessage }}
        </div>

        <div class="md:col-span-2 flex flex-col gap-4">
          <button
            type="submit"
            class="inline-flex w-full items-center justify-center gap-2 rounded-full bg-brand px-5 py-3 text-sm font-semibold text-white transition hover:bg-brand-dark disabled:cursor-not-allowed disabled:opacity-60"
            :disabled="isSubmitting"
          >
            <Icon v-if="isSubmitting" name="ph:spinner-gap-duotone" class="size-4 animate-spin" />
            Üyelik oluştur
          </button>
          <p class="text-center text-sm text-slate-500">
            Zaten üyesin?
            <NuxtLink to="/auth/login" class="font-semibold text-brand hover:text-brand-dark">Giriş yap</NuxtLink>
          </p>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import InputField from '~/components/form/InputField.vue'
import { useAuthStore } from '~/stores/auth'

const auth = useAuthStore()

const form = reactive({
  firstName: '',
  lastName: '',
  email: '',
  password: '',
  passwordConfirm: '',
  agree: false
})

const localError = ref<string | null>(null)
const isSubmitting = computed(() => auth.loading)
const errorMessage = computed(() => localError.value || auth.error)

const onSubmit = async () => {
  if (isSubmitting.value) return
  localError.value = null

  if (form.password !== form.passwordConfirm) {
    localError.value = 'Şifreler birbiriyle eşleşmiyor.'
    return
  }

  if (!form.agree) {
    localError.value = 'Üyelik sözleşmesini onaylamalısın.'
    return
  }

  try {
    await auth.register({
      email: form.email.trim(),
      password: form.password,
      first_name: form.firstName.trim(),
      last_name: form.lastName.trim()
    })
  } catch (error) {
    console.error('Registration failed', error)
  }
}
</script>
