import { Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'

export default function ErrorPage({ status, message }: Readonly<{ status: number, message: string }>) {
  const { __ } = useTranslations()
  const title = __('ui.error.title', {}, 'Request failed')
  return (
    <>
      <Head title={title} />
      <section className="panel placeholder">
        <p className="eyebrow">{title}</p>
        <h1>{status}</h1>
        <p>{__('ui.error.status.' + status, {}, message)}</p>
        <Link href="/" className="button">{__('ui.error.home', {}, 'Back home')}</Link>
      </section>
    </>
  )
}
