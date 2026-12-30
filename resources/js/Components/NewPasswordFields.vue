<script setup lang="ts">
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import AccountField from './AccountField.vue'

const { errors, registration } = defineProps<{
  errors: Record<string, string | undefined>
  registration?: boolean
}>()
const { __ } = useTranslations()
</script>

<template>
  <AccountField
    name="password" type="password" autocomplete="new-password"
    :label="registration ? __('ui.fields.password') : __('ui.fields.new_password')"
    :min-length="8" :max-length="1024" :error="errors.password"
    :help="__('ui.fields.password_help')"
  />
  <AccountField
    name="password_confirmation" type="password" autocomplete="new-password"
    :label="__('ui.fields.confirm_password')"
    :max-length="1024" :error="errors.password_confirmation"
  />
</template>
