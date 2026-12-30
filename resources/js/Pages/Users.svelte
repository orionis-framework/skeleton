<script lang="ts">
  import { Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'

  const { __ } = useTranslations()
</script>

<svelte:head><title>{__('ui.nav.users')}</title></svelte:head>
<section class="panel placeholder">
  <p class="eyebrow">{__('ui.admin.title')}</p>
  <h1>{__('ui.admin.users_title')}</h1>
  <p>{__('ui.admin.users_description')}</p>
  <Link href="/home" class="button">{__('ui.nav.back_dashboard')}</Link>
</section>
