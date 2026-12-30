import { Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'

export default function Users() {
  const { __ } = useTranslations()
  return (
    <>
      <Head title={__('ui.nav.users')} />
      <section className="panel placeholder">
        <p className="eyebrow">{__('ui.admin.title')}</p>
        <h1>{__('ui.admin.users_title')}</h1>
        <p>{__('ui.admin.users_description')}</p>
        <Link href="/home" className="button">{__('ui.nav.back_dashboard')}</Link>
      </section>
    </>
  )
}
