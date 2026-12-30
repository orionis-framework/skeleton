<script setup lang="ts">
import { Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'

const { __ } = useTranslations()
</script>

<template>
  <Head :title="__('ui.nav.roles')" />
  <section class="panel placeholder">
    <p class="eyebrow">{{ __('ui.admin.title') }}</p>
    <h1>{{ __('ui.admin.roles_title') }}</h1>
    <p>{{ __('ui.admin.roles_description') }}</p>
    <Link href="/home" class="button">{{ __('ui.nav.back_dashboard') }}</Link>
  </section>
</template>
