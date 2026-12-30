<script setup lang="ts">
import { computed } from 'vue'
import { Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import type { User } from '../ui'

const { state, user } = defineProps<{
  state: 'verified' | 'already_verified' | 'invalid'
  user: User | null
}>()
const { __ } = useTranslations()
const title = computed(() => __('ui.verify.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel auth-panel">
    <h1>{{ title }}</h1>
    <p v-if="state === 'invalid'" class="alert" role="alert">
      {{ __('ui.verify.invalid') }}
    </p>
    <p v-else class="success">
      {{ state === 'verified'
        ? __('ui.verify.success')
        : __('ui.verify.already_verified') }}
    </p>
    <Link v-if="user" href="/home" class="button">{{ __('ui.nav.to_dashboard') }}</Link>
    <template v-else-if="state === 'invalid'">
      <Link href="/sign-up" class="button">{{ __('ui.register.submit') }}</Link>
      <p class="form-footer"><Link href="/login">{{ __('ui.login.submit') }}</Link></p>
    </template>
    <Link v-else href="/login" class="button">{{ __('ui.login.submit') }}</Link>
  </section>
</template>
