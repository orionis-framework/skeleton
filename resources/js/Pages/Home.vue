<script setup lang="ts">
import { Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import emblem from '../../css/orionis.svg?no-inline'
import Icon from '../Components/Icon.vue'
import type { User } from '../ui'

defineProps<{ user: User }>()
const { __ } = useTranslations()
</script>

<template>
  <Head :title="__('ui.nav.dashboard')" />
  <section class="hero workspace">
    <p class="eyebrow">{{ __('ui.nav.dashboard') }}</p>
    <h1>{{ __('ui.greeting', { name: user.name }) }}</h1>
    <p>{{ __('ui.dashboard.description') }}</p>
    <Link href="/profile" class="button">{{ __('ui.dashboard.view_profile') }} <Icon name="arrow" /></Link>
    <img class="emblem" :src="emblem" alt="" width="600" height="500" />
  </section>
  <section v-if="user.canAdmin" class="modules">
    <h2>{{ __('ui.admin.title') }}</h2>
    <Link href="/admin/roles" class="panel module">
      {{ __('ui.nav.roles') }} <Icon name="arrow" />
    </Link>
    <Link href="/admin/users" class="panel module">
      {{ __('ui.nav.users') }} <Icon name="arrow" />
    </Link>
  </section>
</template>
