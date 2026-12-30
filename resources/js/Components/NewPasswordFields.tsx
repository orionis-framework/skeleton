import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import AccountField from './AccountField'

type Props = Readonly<{
  errors: Record<string, string | undefined>
  registration?: boolean
}>

export default function NewPasswordFields({ errors, registration }: Props) {
  const { __ } = useTranslations()
  return (
    <>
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
    </>
  )
}
