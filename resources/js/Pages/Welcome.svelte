<script lang="ts">
  import { Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import emblem from '../../css/orionis.svg?no-inline'
  import Icon from '../Components/Icon.svelte'
  import type { User } from '../ui'

  let { user, frameworkVersion }: { user: User | null, frameworkVersion: string } = $props()
  const { __ } = useTranslations()
  const resources = $derived([
    {
      href: 'https://svelte.dev/tutorial/svelte/welcome-to-svelte',
      icon: 'book',
      title: __('ui.welcome.learn', { adapter: 'Svelte' }),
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
  let result = $state<'copied' | 'failed' | null>(null)

  $effect(() => {
    if (!result) return
    const timer = setTimeout(() => result = null, 2600)
    return () => clearTimeout(timer)
  })

  async function copy() {
    try {
      await navigator.clipboard.writeText(command)
      result = 'copied'
    } catch {
      result = 'failed'
    }
  }
</script>

<svelte:head><title>{__('ui.welcome.title')}</title></svelte:head>
<section class="hero welcome">
  <div class="intro">
    <p class="stack">Orionis v{frameworkVersion} <span>×</span> Svelte</p>
    <h1>{__('ui.welcome.heading')} <em>{__('ui.welcome.emphasis')}</em></h1>
    <p class="subtitle">{__('ui.welcome.description', { adapter: 'Svelte' })}</p>
    <div class="actions">
      <Link href={user ? '/home' : '/login'} class="button">
        {user ? __('ui.nav.to_dashboard') : __('ui.login.submit')} <Icon name="arrow" />
      </Link>
      <Link href={user ? '/profile' : '/sign-up'} class="button secondary">
        {user ? __('ui.profile.title') : __('ui.welcome.sign_up')}
      </Link>
    </div>
  </div>
  <img class="emblem" src={emblem} alt="" width="600" height="500" fetchpriority="high" />
</section>
<section class="modules">
  <h2>{__('ui.welcome.resources')}</h2>
  {#each resources as { href, icon, title, text } (href)}
    <a {href} target="_blank" rel="noopener noreferrer" class="panel resource">
      <span class="symbol"><Icon name={icon} /></span>
      <h3>{title}</h3>
      <Icon name="external" />
      <p>{text}</p>
    </a>
  {/each}
  <div class="panel resource command">
    <span class="symbol"><Icon name="terminal" /></span>
    <h3>Orionis CLI</h3>
    <button type="button" onclick={copy} aria-label={__('ui.welcome.copy')}>
      <Icon name="copy" />
    </button>
    <code>{command}</code>
    <output>
      {#if result}
        {result === 'copied' ? __('ui.welcome.copied') : __('ui.welcome.copy_failed')}
      {/if}
    </output>
  </div>
</section>
