import 'vite/modulepreload-polyfill'
import '../css/app.css'
import { createInertiaApp } from '@inertiajs/react'
import AppLayout from './Layouts/AppLayout'

createInertiaApp({
  id: 'app',
  pages: './Pages',
  layout: () => AppLayout,
})
