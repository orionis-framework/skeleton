import { Form, Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import AccountField from '../Components/AccountField'
import NewPasswordFields from '../Components/NewPasswordFields'

export default function Register() {
  const { __ } = useTranslations()
  const title = __('ui.register.title')
  return (
    <>
      <Head title={title} />
      <section className="panel auth-panel">
        <h1>{title}</h1>
        <Form
          action="/sign-up" method="post" noValidate
          resetOnSuccess resetOnError={['password', 'password_confirmation']}
        >
          {({ errors, processing }) => (
            <>
              {errors.form && (
                <p className="alert" role="alert">{errors.form}</p>
              )}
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
              <NewPasswordFields errors={errors} registration />
              <button type="submit" disabled={processing}>{__('ui.register.submit')}</button>
            </>
          )}
        </Form>
        <p className="form-footer">{__('ui.register.has_account')} <Link href="/login">{__('ui.login.submit')}</Link></p>
      </section>
    </>
  )
}
