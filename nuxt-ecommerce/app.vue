<template>
  <div class="relative min-h-screen text-emerald-50">
    <AnimatedBackdrop />
    <NuxtRouteAnnouncer />
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
  </div>
</template>

<script setup lang="ts">
import AnimatedBackdrop from '~/components/ui/AnimatedBackdrop.vue'
</script>
