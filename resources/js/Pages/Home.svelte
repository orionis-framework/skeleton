<script lang="ts">
  import { Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import emblem from '../../css/orionis.svg?no-inline'
  import Icon from '../Components/Icon.svelte'
  import type { User } from '../ui'

  let { user }: { user: User } = $props()
  const { __ } = useTranslations()
</script>

<svelte:head><title>{__('ui.nav.dashboard')}</title></svelte:head>
<section class="hero workspace">
  <p class="eyebrow">{__('ui.nav.dashboard')}</p>
  <h1>{__('ui.greeting', { name: user.name })}</h1>
  <p>{__('ui.dashboard.description')}</p>
  <Link href="/profile" class="button">{__('ui.dashboard.view_profile')} <Icon name="arrow" /></Link>
  <img class="emblem" src={emblem} alt="" width="600" height="500" />
</section>
{#if user.canAdmin}
  <section class="modules">
    <h2>{__('ui.admin.title')}</h2>
    <Link href="/admin/roles" class="panel module">
      {__('ui.nav.roles')} <Icon name="arrow" />
    </Link>
    <Link href="/admin/users" class="panel module">
      {__('ui.nav.users')} <Icon name="arrow" />
    </Link>
  </section>
{/if}
