<script lang="ts">
  import { Form } from '@inertiajs/svelte'
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import AccountField from '../Components/AccountField.svelte'
  import NewPasswordFields from '../Components/NewPasswordFields.svelte'
  import type { User } from '../ui'

  let { user }: { user: User } = $props()
  const { __ } = useTranslations()
  const title = $derived(__('ui.profile.title'))
</script>

<svelte:head><title>{title}</title></svelte:head>
<section class="panel profile-panel">
  <h1>{title}</h1>
  <h2>{__('ui.profile.account')}</h2>
  <dl>
    <dt>{__('ui.fields.name')}</dt>
    <dd>{user.name}</dd>
    <dt>{__('ui.fields.email')}</dt>
    <dd>{user.email}</dd>
    <dt>{__('ui.profile.verification')}</dt>
    <dd>{user.verified ? __('ui.profile.verified') : __('ui.profile.pending')}</dd>
  </dl>
  <h2>{__('ui.profile.change_password')}</h2>
  <p class="subtitle">{__('ui.profile.description')}</p>
  <Form action="/profile/password" method="post" novalidate resetOnSuccess resetOnError>
    {#snippet children({ errors, processing })}
      {#if errors.form}
        <p class="alert" role="alert">{errors.form}</p>
      {/if}
      <AccountField
        name="current_password" type="password" autocomplete="current-password"
        label={__('ui.fields.current_password')} error={errors.current_password}
        maxLength={1024}
      />
      <NewPasswordFields {errors} />
      <button type="submit" disabled={processing}>{__('ui.profile.submit')}</button>
    {/snippet}
  </Form>
</section>
