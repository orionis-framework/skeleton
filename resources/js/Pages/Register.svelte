<script lang="ts">
  import { Form, Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import AccountField from '../Components/AccountField.svelte'
  import NewPasswordFields from '../Components/NewPasswordFields.svelte'

  const { __ } = useTranslations()
  const title = $derived(__('ui.register.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel auth-panel">
  <h1>{title}</h1>
  <Form
    action="/sign-up" method="post" novalidate
    resetOnSuccess resetOnError={['password', 'password_confirmation']}
  >
    {#snippet children({ errors, processing })}
      {#if errors.form}
        <p class="alert" role="alert">{errors.form}</p>
      {/if}
      <AccountField
        name="name" type="text" autocomplete="name"
        label={__('ui.fields.name')} error={errors.name}
        minLength={6} maxLength={255}
        help={__('ui.register.name_help')}
      />
      <AccountField
        name="email" type="email" autocomplete="email"
        label={__('ui.fields.email')} error={errors.email}
        maxLength={255}
      />
      <NewPasswordFields {errors} registration />
      <button type="submit" disabled={processing}>{__('ui.register.submit')}</button>
    {/snippet}
  </Form>
  <p class="form-footer">{__('ui.register.has_account')} <Link href="/login">{__('ui.login.submit')}</Link></p>
</section>
