<script lang="ts">
  import { Form, Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import NewPasswordFields from '../Components/NewPasswordFields.svelte'

  let { valid, challenge }: { valid: boolean; challenge: string } = $props()
  const { __ } = useTranslations()
  const title = $derived(__('ui.reset.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel auth-panel">
  <h1>{title}</h1>
  {#if valid}
    <p class="subtitle">{__('ui.reset.description')}</p>
    <Form action="/reset-password" method="post" novalidate resetOnSuccess resetOnError>
      {#snippet children({ errors, processing })}
        {#if errors.form}
          <p class="alert" role="alert">{errors.form}</p>
        {/if}
        <input type="hidden" name="challenge" value={challenge} />
        {#if errors.challenge}
          <p class="alert" role="alert">{errors.challenge}</p>
        {/if}
        <NewPasswordFields {errors} />
        <button type="submit" disabled={processing}>{__('ui.reset.submit')}</button>
      {/snippet}
    </Form>
  {:else}
    <p class="alert" role="alert">{__('ui.reset.invalid')}</p>
    <Link href="/forgot-password" class="button">{__('ui.reset.request')}</Link>
  {/if}
  <p class="form-footer"><Link href="/login">{__('ui.nav.back_login')}</Link></p>
</section>
