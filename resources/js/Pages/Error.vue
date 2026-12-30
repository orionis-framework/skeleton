<script setup lang="ts">
import { computed } from 'vue'
import { Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'

defineProps<{ status: number, message: string }>()
const { __ } = useTranslations()
const title = computed(() => __('ui.error.title', {}, 'Request failed'))
</script>

<template>
  <Head :title="title" />
  <section class="panel placeholder">
    <p class="eyebrow">{{ title }}</p>
    <h1>{{ status }}</h1>
    <p>{{ __('ui.error.status.' + status, {}, message) }}</p>
    <Link href="/" class="button">{{ __('ui.error.home', {}, 'Back home') }}</Link>
  </section>
</template>
