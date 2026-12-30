import { defineConfig } from 'vite'
import orionis from '@orionis-framework/vite-plugin/inertia'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [orionis({ entry: 'resources/js/app.tsx' }), react()],
})
