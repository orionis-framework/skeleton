<script setup lang="ts">
import { computed } from 'vue'
import { Form, Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import AccountField from '../Components/AccountField.vue'
import NewPasswordFields from '../Components/NewPasswordFields.vue'

const { __ } = useTranslations()
const title = computed(() => __('ui.register.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel auth-panel">
    <h1>{{ title }}</h1>
    <Form
      action="/sign-up" method="post" novalidate
      reset-on-success :reset-on-error="['password', 'password_confirmation']"
      v-slot="{ errors, processing }"
    >
      <p v-if="errors.form" class="alert" role="alert">{{ errors.form }}</p>
      <AccountField
        name="name" type="text" autocomplete="name"
        :label="__('ui.fields.name')" :error="errors.name"
        :min-length="6" :max-length="255"
        :help="__('ui.register.name_help')"
      />
      <AccountField
        name="email" type="email" autocomplete="email"
        :label="__('ui.fields.email')" :error="errors.email"
        :max-length="255"
      />
      <NewPasswordFields :errors="errors" registration />
      <button type="submit" :disabled="processing">{{ __('ui.register.submit') }}</button>
    </Form>
    <p class="form-footer">{{ __('ui.register.has_account') }} <Link href="/login">{{ __('ui.login.submit') }}</Link></p>
  </section>
</template>
