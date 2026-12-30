import { Form, Head } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import AccountField from '../Components/AccountField'
import NewPasswordFields from '../Components/NewPasswordFields'
import type { User } from '../ui'

type Props = Readonly<{ user: User }>

export default function Profile({ user }: Props) {
  const { __ } = useTranslations()
  const title = __('ui.profile.title')
  return (
    <>
      <Head title={title} />
      <section className="panel profile-panel">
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
        <p className="subtitle">{__('ui.profile.description')}</p>
        <Form action="/profile/password" method="post" noValidate resetOnSuccess resetOnError>
          {({ errors, processing }) => (
            <>
              {errors.form && (
                <p className="alert" role="alert">{errors.form}</p>
              )}
              <AccountField
                name="current_password" type="password" autocomplete="current-password"
                label={__('ui.fields.current_password')} error={errors.current_password}
                maxLength={1024}
              />
              <NewPasswordFields errors={errors} />
              <button type="submit" disabled={processing}>{__('ui.profile.submit')}</button>
            </>
          )}
        </Form>
      </section>
    </>
  )
}
