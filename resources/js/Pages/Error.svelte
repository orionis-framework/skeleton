<script lang="ts">
  import { Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'

  let { status, message }: { status: number, message: string } = $props()
  const { __ } = useTranslations()
  const title = $derived(__('ui.error.title', {}, 'Request failed'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel placeholder">
  <p class="eyebrow">{title}</p>
  <h1>{status}</h1>
  <p>{__('ui.error.status.' + status, {}, message)}</p>
  <Link href="/" class="button">{__('ui.error.home', {}, 'Back home')}</Link>
</section>
