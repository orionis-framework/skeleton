<script setup lang="ts">
import { computed } from 'vue'
import { Form, Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import AccountField from '../Components/AccountField.vue'

const { __ } = useTranslations()
const title = computed(() => __('ui.forgot.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel auth-panel">
    <h1>{{ title }}</h1>
    <p class="subtitle">{{ __('ui.forgot.description') }}</p>
    <Form action="/forgot-password" method="post" novalidate reset-on-success v-slot="{ errors, processing }">
      <p v-if="errors.form" class="alert" role="alert">{{ errors.form }}</p>
      <AccountField
        name="email" type="email" autocomplete="email"
        :label="__('ui.fields.email')" :error="errors.email"
        :max-length="255"
      />
      <button type="submit" :disabled="processing">{{ __('ui.forgot.submit') }}</button>
    </Form>
    <p class="form-footer"><Link href="/login">{{ __('ui.nav.back_login') }}</Link></p>
  </section>
</template>
