import { Form, Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import NewPasswordFields from '../Components/NewPasswordFields'

type Props = Readonly<{ valid: boolean; challenge: string }>

export default function ResetPassword({ valid, challenge }: Props) {
  const { __ } = useTranslations()
  const title = __('ui.reset.title')
  return (
    <>
      <Head title={title} />
      <section className="panel auth-panel">
        <h1>{title}</h1>
        {valid ? (
          <>
            <p className="subtitle">{__('ui.reset.description')}</p>
            <Form action="/reset-password" method="post" noValidate resetOnSuccess resetOnError>
              {({ errors, processing }) => (
                <>
                  {errors.form && (
                    <p className="alert" role="alert">{errors.form}</p>
                  )}
                  <input type="hidden" name="challenge" value={challenge} />
                  {errors.challenge && (
                    <p className="alert" role="alert">{errors.challenge}</p>
                  )}
                  <NewPasswordFields errors={errors} />
                  <button type="submit" disabled={processing}>{__('ui.reset.submit')}</button>
                </>
              )}
            </Form>
          </>
        ) : (
          <>
            <p className="alert" role="alert">{__('ui.reset.invalid')}</p>
            <Link href="/forgot-password" className="button">{__('ui.reset.request')}</Link>
          </>
        )}
        <p className="form-footer"><Link href="/login">{__('ui.nav.back_login')}</Link></p>
      </section>
    </>
  )
}
