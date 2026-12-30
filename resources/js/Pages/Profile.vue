<script setup lang="ts">
import { computed } from 'vue'
import { Form, Head } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import AccountField from '../Components/AccountField.vue'
import NewPasswordFields from '../Components/NewPasswordFields.vue'
import type { User } from '../ui'

const { user } = defineProps<{ user: User }>()
const { __ } = useTranslations()
const title = computed(() => __('ui.profile.title'))
</script>

<template>
  <Head :title="title" />
  <section class="panel profile-panel">
    <h1>{{ title }}</h1>
    <h2>{{ __('ui.profile.account') }}</h2>
    <dl>
      <dt>{{ __('ui.fields.name') }}</dt>
      <dd>{{ user.name }}</dd>
      <dt>{{ __('ui.fields.email') }}</dt>
      <dd>{{ user.email }}</dd>
      <dt>{{ __('ui.profile.verification') }}</dt>
      <dd>{{ user.verified ? __('ui.profile.verified') : __('ui.profile.pending') }}</dd>
    </dl>
    <h2>{{ __('ui.profile.change_password') }}</h2>
    <p class="subtitle">{{ __('ui.profile.description') }}</p>
    <Form
      action="/profile/password" method="post" novalidate
      reset-on-success reset-on-error
      v-slot="{ errors, processing }"
    >
      <p v-if="errors.form" class="alert" role="alert">{{ errors.form }}</p>
      <AccountField
        name="current_password" type="password" autocomplete="current-password"
        :label="__('ui.fields.current_password')" :error="errors.current_password"
        :max-length="1024"
      />
      <NewPasswordFields :errors="errors" />
      <button type="submit" :disabled="processing">{{ __('ui.profile.submit') }}</button>
    </Form>
  </section>
</template>
