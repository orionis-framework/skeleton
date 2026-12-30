<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { Head, Link } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import emblem from '../../css/orionis.svg?no-inline'
import Icon from '../Components/Icon.vue'
import type { User } from '../ui'

defineProps<{ user: User | null, frameworkVersion: string }>()
const { __ } = useTranslations()
const resources = computed(() => [
  {
    href: 'https://vuejs.org/guide/quick-start.html',
    icon: 'book',
    title: __('ui.welcome.learn', { adapter: 'Vue' }),
    text: __('ui.welcome.component'),
  },
  {
    href: 'https://inertiajs.com/',
    icon: 'layers',
    title: 'Inertia.js',
    text: __('ui.welcome.routing'),
  },
] as const)

const command = 'uv run orionis list'
const result = ref<'copied' | 'failed' | null>(null)

watch(result, (value, _, onCleanup) => {
  if (!value) return
  const timer = setTimeout(() => { result.value = null }, 2600)
  onCleanup(() => clearTimeout(timer))
})

async function copy() {
  try {
    await navigator.clipboard.writeText(command)
    result.value = 'copied'
  } catch {
    result.value = 'failed'
  }
}
</script>

<template>
  <Head :title="__('ui.welcome.title')" />
  <section class="hero welcome">
    <div class="intro">
      <p class="stack">Orionis v{{ frameworkVersion }} <span>×</span> Vue</p>
      <h1>{{ __('ui.welcome.heading') }} <em>{{ __('ui.welcome.emphasis') }}</em></h1>
      <p class="subtitle">{{ __('ui.welcome.description', { adapter: 'Vue' }) }}</p>
      <div class="actions">
        <Link :href="user ? '/home' : '/login'" class="button">
          {{ user ? __('ui.nav.to_dashboard') : __('ui.login.submit') }} <Icon name="arrow" />
        </Link>
        <Link :href="user ? '/profile' : '/sign-up'" class="button secondary">
          {{ user ? __('ui.profile.title') : __('ui.welcome.sign_up') }}
        </Link>
      </div>
    </div>
    <img class="emblem" :src="emblem" alt="" width="600" height="500" fetchpriority="high" />
  </section>
  <section class="modules">
    <h2>{{ __('ui.welcome.resources') }}</h2>
    <a
      v-for="{ href, icon, title, text } in resources" :key="href"
      :href="href" target="_blank" rel="noopener noreferrer" class="panel resource"
    >
      <span class="symbol"><Icon :name="icon" /></span>
      <h3>{{ title }}</h3>
      <Icon name="external" />
      <p>{{ text }}</p>
    </a>
    <div class="panel resource command">
      <span class="symbol"><Icon name="terminal" /></span>
      <h3>Orionis CLI</h3>
      <button type="button" :aria-label="__('ui.welcome.copy')" @click="copy">
        <Icon name="copy" />
      </button>
      <code>{{ command }}</code>
      <output>{{ result && (result === 'copied' ? __('ui.welcome.copied') : __('ui.welcome.copy_failed')) }}</output>
    </div>
  </section>
</template>
