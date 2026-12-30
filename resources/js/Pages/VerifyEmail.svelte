<script lang="ts">
  import { Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import type { User } from '../ui'

  let { state, user }: {
    state: 'verified' | 'already_verified' | 'invalid'
    user: User | null
  } = $props()
  const { __ } = useTranslations()
  const title = $derived(__('ui.verify.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel auth-panel">
  <h1>{title}</h1>
  {#if state === 'invalid'}
    <p class="alert" role="alert">
      {__('ui.verify.invalid')}
    </p>
  {:else}
    <p class="success">
      {state === 'verified'
        ? __('ui.verify.success')
        : __('ui.verify.already_verified')}
    </p>
  {/if}
  {#if user}
    <Link href="/home" class="button">{__('ui.nav.to_dashboard')}</Link>
  {:else if state === 'invalid'}
    <Link href="/sign-up" class="button">{__('ui.register.submit')}</Link>
    <p class="form-footer"><Link href="/login">{__('ui.login.submit')}</Link></p>
  {:else}
    <Link href="/login" class="button">{__('ui.login.submit')}</Link>
  {/if}
</section>
