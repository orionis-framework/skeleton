<script setup lang="ts">
import { computed } from 'vue'
import { Link, usePage } from '@inertiajs/vue3'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import Icon from '../Components/Icon.vue'
import { brandMark, workspaceLinks, type SharedProps } from '../ui'

const page = usePage<SharedProps>()
const { __ } = useTranslations()
const user = computed(() => page.props.user)
</script>

<template>
  <div class="shell">
    <a href="#content" class="skip-link">{{ __('ui.nav.skip', {}, 'Skip to content') }}</a>
    <header>
      <div class="wrap bar">
        <Link href="/" class="brand">
          <img :src="brandMark" alt="" width="38" height="38" />
          {{ page.props.appName || 'Orionis' }}
        </Link>
        <div v-if="user" class="account">
          <span>{{ user.name }}</span>
          <Link href="/logout" method="post" as="button" class="button secondary">
            {{ __('ui.nav.sign_out') }}
          </Link>
        </div>
        <nav v-else :aria-label="__('ui.nav.resources', {}, 'Resources')">
          <a href="https://docs.orionis-framework.com/" target="_blank" rel="noopener noreferrer">
            <Icon name="book" /> {{ __('ui.nav.documentation', {}, 'Documentation') }}
          </a>
          <a href="https://github.com/orionis-framework/framework" target="_blank" rel="noopener noreferrer">
            <Icon name="github" /> GitHub
          </a>
        </nav>
      </div>
      <nav v-if="user" class="wrap tabs" :aria-label="__('ui.nav.workspace')">
        <Link v-for="link in workspaceLinks(user, __)" :key="link.href"
              :href="link.href" :aria-current="page.component === link.component ? 'page' : undefined">
          {{ link.title }}
        </Link>
      </nav>
    </header>
    <main id="content" class="wrap" tabindex="-1">
      <output v-if="typeof page.flash?.notice === 'string'" class="success">{{ page.flash.notice }}</output>
      <p v-if="typeof page.flash?.error === 'string'" role="alert" class="alert">{{ page.flash.error }}</p>
      <slot />
    </main>
    <footer>
      <div class="wrap bar">
        <span>Orionis Framework · {{ __('ui.nav.license', {}, 'MIT License') }}</span>
        <span>Python <span aria-hidden="true">·</span> Inertia <span aria-hidden="true">·</span> Vue</span>
      </div>
    </footer>
  </div>
</template>
