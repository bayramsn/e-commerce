import { defineConfig } from 'vitest/config'
import { fileURLToPath } from 'node:url'

const r = (path: string) => fileURLToPath(new URL(path, import.meta.url))

export default defineConfig({
  test: {
    globals: true,
    environment: 'node',
    alias: {
      '~': r('./'),
      '~~': r('./'),
      '@': r('./'),
      '@@': r('./'),
      '@/': r('./'),
      '~/': r('./'),
      '~~/': r('./')
    }
  }
})
