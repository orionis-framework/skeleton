import { defineConfig } from 'vite'
import orionis from '@orionis-framework/vite-plugin/inertia'
import { svelte } from '@sveltejs/vite-plugin-svelte'

export default defineConfig({
  plugins: [orionis(), svelte()],
})
