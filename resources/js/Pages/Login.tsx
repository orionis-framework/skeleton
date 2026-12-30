import { Form, Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import AccountField from '../Components/AccountField'

export default function Login() {
  const { __ } = useTranslations()
  const title = __('ui.login.title')
  return (
    <>
      <Head title={title} />
      <section className="panel auth-panel">
        <h1>{title}</h1>
        <Form action="/login" method="post" noValidate resetOnSuccess resetOnError={['password']}>
          {({ errors, processing }) => (
            <>
              {errors.form && (
                <p className="alert" role="alert">{errors.form}</p>
              )}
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
              <div className="form-row">
                <label className="check" htmlFor="remember">
                  <input id="remember" type="checkbox" name="remember" value="on" />
                  {__('ui.login.remember')}
                </label>
                <Link href="/forgot-password">{__('ui.login.forgot')}</Link>
              </div>
              {errors.remember && (
                <p className="field-error" role="alert">{errors.remember}</p>
              )}
              <button type="submit" disabled={processing}>{__('ui.login.submit')}</button>
            </>
          )}
        </Form>
        <p className="form-footer">{__('ui.login.new')} <Link href="/sign-up">{__('ui.login.sign_up')}</Link></p>
      </section>
    </>
  )
}
