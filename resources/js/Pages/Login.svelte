<script lang="ts">
  import { Form, Link } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import AccountField from '../Components/AccountField.svelte'

  const { __ } = useTranslations()
  const title = $derived(__('ui.login.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel auth-panel">
  <h1>{title}</h1>
  <Form action="/login" method="post" novalidate resetOnSuccess resetOnError={['password']}>
    {#snippet children({ errors, processing })}
      {#if errors.form}
        <p class="alert" role="alert">{errors.form}</p>
      {/if}
      <AccountField
        name="email" type="email" autocomplete="username"
        label={__('ui.fields.email')} error={errors.email}
        minLength={5} maxLength={255}
      />
      <AccountField
        name="password" type="password" autocomplete="current-password"
        label={__('ui.fields.password')} error={errors.password}
        minLength={8} maxLength={4096}
      />
      <div class="form-row">
        <label class="check" for="remember">
          <input id="remember" type="checkbox" name="remember" value="on" />
          {__('ui.login.remember')}
        </label>
        <Link href="/forgot-password">{__('ui.login.forgot')}</Link>
      </div>
      {#if errors.remember}
        <p class="field-error" role="alert">{errors.remember}</p>
      {/if}
      <button type="submit" disabled={processing}>{__('ui.login.submit')}</button>
    {/snippet}
  </Form>
  <p class="form-footer">{__('ui.login.new')} <Link href="/sign-up">{__('ui.login.sign_up')}</Link></p>
</section>
