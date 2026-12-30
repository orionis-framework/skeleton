import { Form, Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import AccountField from '../Components/AccountField'

export default function ForgotPassword() {
  const { __ } = useTranslations()
  const title = __('ui.forgot.title')
  return (
    <>
      <Head title={title} />
      <section className="panel auth-panel">
        <h1>{title}</h1>
        <p className="subtitle">{__('ui.forgot.description')}</p>
        <Form action="/forgot-password" method="post" noValidate resetOnSuccess>
          {({ errors, processing }) => (
            <>
              {errors.form && (
                <p className="alert" role="alert">{errors.form}</p>
              )}
              <AccountField
                name="email" type="email" autocomplete="email"
                label={__('ui.fields.email')} error={errors.email}
                maxLength={255}
              />
              <button type="submit" disabled={processing}>{__('ui.forgot.submit')}</button>
            </>
          )}
        </Form>
        <p className="form-footer"><Link href="/login">{__('ui.nav.back_login')}</Link></p>
      </section>
    </>
  )
}
