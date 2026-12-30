<script lang="ts">
  import { Form, Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import AccountField from '../Components/AccountField.svelte'

  const { __ } = useTranslations()
  const title = $derived(__('ui.forgot.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel auth-panel">
  <h1>{title}</h1>
  <p class="subtitle">{__('ui.forgot.description')}</p>
  <Form action="/forgot-password" method="post" novalidate resetOnSuccess>
    {#snippet children({ errors, processing })}
      {#if errors.form}
        <p class="alert" role="alert">{errors.form}</p>
      {/if}
      <AccountField
        name="email" type="email" autocomplete="email"
        label={__('ui.fields.email')} error={errors.email}
        maxLength={255}
      />
      <button type="submit" disabled={processing}>{__('ui.forgot.submit')}</button>
    {/snippet}
  </Form>
  <p class="form-footer"><Link href="/login">{__('ui.nav.back_login')}</Link></p>
</section>
