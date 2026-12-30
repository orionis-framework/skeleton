<script setup lang="ts">
import { computed } from 'vue'
import { Form, Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import AccountField from '../Components/AccountField.vue'

const { __ } = useTranslations()
const title = computed(() => __('ui.login.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel auth-panel">
    <h1>{{ title }}</h1>
    <Form
      action="/login" method="post" novalidate
      reset-on-success :reset-on-error="['password']"
      v-slot="{ errors, processing }"
    >
      <p v-if="errors.form" class="alert" role="alert">{{ errors.form }}</p>
      <AccountField
        name="email" type="email" autocomplete="username"
        :label="__('ui.fields.email')" :error="errors.email"
        :min-length="5" :max-length="255"
      />
      <AccountField
        name="password" type="password" autocomplete="current-password"
        :label="__('ui.fields.password')" :error="errors.password"
        :min-length="8" :max-length="4096"
      />
      <div class="form-row">
        <label class="check" for="remember">
          <input id="remember" type="checkbox" name="remember" value="on" />
          {{ __('ui.login.remember') }}
        </label>
        <Link href="/forgot-password">{{ __('ui.login.forgot') }}</Link>
      </div>
      <p v-if="errors.remember" class="field-error" role="alert">{{ errors.remember }}</p>
      <button type="submit" :disabled="processing">{{ __('ui.login.submit') }}</button>
    </Form>
    <p class="form-footer">{{ __('ui.login.new') }} <Link href="/sign-up">{{ __('ui.login.sign_up') }}</Link></p>
  </section>
</template>
