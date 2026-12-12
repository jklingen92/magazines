import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Proxying /api keeps the session + CSRF cookies same-origin in dev.
export default defineConfig({
  plugins: [react()],
  server: { proxy: { '/api': 'http://localhost:8000' } },
  test: {
    environment: 'jsdom',
    setupFiles: './src/test/setup.js',
  },
})
