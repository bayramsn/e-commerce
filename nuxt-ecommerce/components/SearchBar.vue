<template>
  <form class="relative" @submit.prevent="navigate">
    <span class="absolute left-3 top-1/2 -translate-y-1/2 text-mint-soft">
      <Icon name="ph:magnifying-glass-duotone" class="size-4" />
    </span>
    <input
      v-model="query"
      type="search"
      name="search"
      :placeholder="placeholder"
      class="w-64 rounded-full border border-white/20 bg-white/10 py-2 pl-9 pr-4 text-sm text-white shadow-lg shadow-emerald-900/30 backdrop-blur-xl transition placeholder:text-mint-soft focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/30"
    />
  </form>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'

const props = withDefaults(
  defineProps<{
    placeholder?: string
  }>(),
  {
    placeholder: 'Ürün ara...'
  }
)

const query = ref('')
const router = useRouter()

const navigate = () => {
  router.push({ path: '/products', query: query.value ? { search: query.value } : undefined })
}

watch(
  () => props.placeholder,
  () => {
    query.value = ''
  }
)
</script>
