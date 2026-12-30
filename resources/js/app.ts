import 'vite/modulepreload-polyfill'
import '../css/app.css'
import { createInertiaApp } from '@inertiajs/svelte'
import AppLayout from './Layouts/AppLayout.svelte'

createInertiaApp({
  id: 'app',
  pages: './Pages',
  layout: () => AppLayout,
})
