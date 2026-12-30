import { Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import type { User } from '../ui'

type Props = Readonly<{
  state: 'verified' | 'already_verified' | 'invalid'
  user: User | null
}>

export default function VerifyEmail({ state, user }: Props) {
  const { __ } = useTranslations()
  const title = __('ui.verify.title')
  const canRegister = !user && state === 'invalid'

  return (
    <>
      <Head title={title} />
      <section className="panel auth-panel">
        <h1>{title}</h1>
        {state === 'invalid' ? (
          <p className="alert" role="alert">
            {__('ui.verify.invalid')}
          </p>
        ) : (
          <p className="success">
            {state === 'verified'
              ? __('ui.verify.success')
              : __('ui.verify.already_verified')}
          </p>
        )}
        {canRegister ? (
          <>
            <Link href="/sign-up" className="button">{__('ui.register.submit')}</Link>
            <p className="form-footer"><Link href="/login">{__('ui.login.submit')}</Link></p>
          </>
        ) : (
          <Link href={user ? '/home' : '/login'} className="button">
            {user ? __('ui.nav.to_dashboard') : __('ui.login.submit')}
          </Link>
        )}
      </section>
    </>
  )
}
