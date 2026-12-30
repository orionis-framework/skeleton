<script lang="ts">
  import { Link, usePage } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import type { Snippet } from 'svelte'
  import Icon from '../Components/Icon.svelte'
  import { brandMark, workspaceLinks, type SharedProps } from '../ui'

  let { children }: { children: Snippet } = $props()
  const page = usePage<SharedProps>()
  const { __ } = useTranslations()
  const user = $derived(page.props.user)
</script>

<div class="shell">
  <a href="#content" class="skip-link">{__('ui.nav.skip', {}, 'Skip to content')}</a>
  <header>
    <div class="wrap bar">
      <Link href="/" class="brand">
        <img src={brandMark} alt="" width="38" height="38" />
        {page.props.appName || 'Orionis'}
      </Link>
      {#if user}
        <div class="account">
          <span>{user.name}</span>
          <Link href="/logout" method="post" as="button" class="button secondary">
            {__('ui.nav.sign_out')}
          </Link>
        </div>
      {:else}
        <nav aria-label={__('ui.nav.resources', {}, 'Resources')}>
          <a href="https://docs.orionis-framework.com/" target="_blank" rel="noopener noreferrer">
            <Icon name="book" /> {__('ui.nav.documentation', {}, 'Documentation')}
          </a>
          <a href="https://github.com/orionis-framework/framework" target="_blank" rel="noopener noreferrer">
            <Icon name="github" /> GitHub
          </a>
        </nav>
      {/if}
    </div>
    {#if user}
      <nav class="wrap tabs" aria-label={__('ui.nav.workspace')}>
        {#each workspaceLinks(user, __) as link (link.href)}
          <Link href={link.href} aria-current={page.component === link.component ? 'page' : undefined}>
            {link.title}
          </Link>
        {/each}
      </nav>
    {/if}
  </header>
  <main id="content" class="wrap" tabindex="-1">
    {#if typeof page.flash?.notice === 'string'}<output class="success">{page.flash.notice}</output>{/if}
    {#if typeof page.flash?.error === 'string'}<p role="alert" class="alert">{page.flash.error}</p>{/if}
    {@render children()}
  </main>
  <footer>
    <div class="wrap bar">
      <span>Orionis Framework · {__('ui.nav.license', {}, 'MIT License')}</span>
      <span>Python <span aria-hidden="true">·</span> Inertia <span aria-hidden="true">·</span> Svelte</span>
    </div>
  </footer>
</div>
