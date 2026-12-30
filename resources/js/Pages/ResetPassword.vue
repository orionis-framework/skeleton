<script setup lang="ts">
import { computed } from 'vue'
import { Form, Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import NewPasswordFields from '../Components/NewPasswordFields.vue'

const { valid, challenge } = defineProps<{ valid: boolean; challenge: string }>()
const { __ } = useTranslations()
const title = computed(() => __('ui.reset.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel auth-panel">
    <h1>{{ title }}</h1>
    <template v-if="valid">
      <p class="subtitle">{{ __('ui.reset.description') }}</p>
      <Form
        action="/reset-password" method="post" novalidate
        reset-on-success reset-on-error
        v-slot="{ errors, processing }"
      >
        <p v-if="errors.form" class="alert" role="alert">{{ errors.form }}</p>
        <input type="hidden" name="challenge" :value="challenge" />
        <p v-if="errors.challenge" class="alert" role="alert">{{ errors.challenge }}</p>
        <NewPasswordFields :errors="errors" />
        <button type="submit" :disabled="processing">{{ __('ui.reset.submit') }}</button>
      </Form>
    </template>
    <template v-else>
      <p class="alert" role="alert">{{ __('ui.reset.invalid') }}</p>
      <Link href="/forgot-password" class="button">{{ __('ui.reset.request') }}</Link>
    </template>
    <p class="form-footer"><Link href="/login">{{ __('ui.nav.back_login') }}</Link></p>
  </section>
</template>
