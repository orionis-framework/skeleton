import 'vite/modulepreload-polyfill'
import '../css/app.css'
import { createInertiaApp } from '@inertiajs/vue3'
import AppLayout from './Layouts/AppLayout.vue'

createInertiaApp({
  id: 'app',
  pages: './Pages',
  layout: () => AppLayout,
})
