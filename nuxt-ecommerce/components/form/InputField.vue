<template>
  <label class="flex flex-col gap-2 text-sm text-mint-muted">
    <span class="text-xs font-semibold uppercase tracking-[0.3em] text-brand-light">{{ label }}</span>
    <input
      :value="modelValue"
      :type="type"
      :name="name"
      :autocomplete="autocomplete"
      :placeholder="placeholder"
      :required="required"
      class="rounded-xl border border-white/20 bg-white/10 px-4 py-2.5 text-sm text-white transition placeholder:text-mint-soft focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/30"
      @input="onInput"
    >
  </label>
</template>

<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    modelValue: string
    label: string
    type?: string
    name?: string
    autocomplete?: string
    placeholder?: string
    required?: boolean
  }>(),
  {
    type: 'text',
    name: undefined,
    autocomplete: undefined,
    placeholder: '',
    required: false
  }
)

const emit = defineEmits<{ 'update:modelValue': [value: string] }>()

const onInput = (event: Event) => {
  emit('update:modelValue', (event.target as HTMLInputElement).value)
}
</script>
