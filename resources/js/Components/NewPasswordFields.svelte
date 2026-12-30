<script lang="ts">
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import AccountField from './AccountField.svelte'

  type Props = {
    errors: Record<string, string | undefined>
    registration?: boolean
  }

  let { errors, registration }: Props = $props()
  const { __ } = useTranslations()
</script>

<AccountField
  name="password" type="password" autocomplete="new-password"
  label={registration ? __('ui.fields.password') : __('ui.fields.new_password')}
  minLength={8} maxLength={1024} error={errors.password}
  help={__('ui.fields.password_help')}
/>
<AccountField
  name="password_confirmation" type="password" autocomplete="new-password"
  label={__('ui.fields.confirm_password')}
  maxLength={1024} error={errors.password_confirmation}
/>
