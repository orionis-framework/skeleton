import { defineConfig } from 'vite'
import orionis from '@orionis-framework/vite-plugin/inertia'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [orionis(), vue()],
})
