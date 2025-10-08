import { defineNuxtConfig } from 'nuxt/config'

// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
  modules: ['@nuxtjs/tailwindcss', '@pinia/nuxt', '@vueuse/nuxt', '@nuxt/icon'],
  nitro: {
    devProxy: {
      '/api': {
        target: process.env.NUXT_DEV_PROXY_TARGET || 'http://localhost:8000/api',
        prependPath: false
      }
    }
  },
  hooks: {
    'components:extend'(components) {
      for (const component of [...components]) {
        if (component.filePath?.includes('modulepreload-polyfill')) {
          const index = components.indexOf(component)
          if (index !== -1) {
            components.splice(index, 1)
          }
        }
      }
    }
  },
  app: {
    head: {
      titleTemplate: '%s · Aurora Market',
      meta: [
        { name: 'description', content: 'Aurora Market - modern Nuxt e-commerce experience' }
      ],
      link: [
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        {
          rel: 'stylesheet',
          href: 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap'
        }
      ]
    }
  },
  runtimeConfig: {
    public: {
      siteName: 'Aurora Market',
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://localhost:8000/api'
    }
  }
})
