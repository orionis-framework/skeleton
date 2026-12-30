import { Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import emblem from '../../css/orionis.svg?no-inline'
import Icon from '../Components/Icon'
import type { User } from '../ui'

export default function Home({ user }: Readonly<{ user: User }>) {
  const { __ } = useTranslations()
  return (
    <>
      <Head title={__('ui.nav.dashboard')} />
      <section className="hero workspace">
        <p className="eyebrow">{__('ui.nav.dashboard')}</p>
        <h1>{__('ui.greeting', { name: user.name })}</h1>
        <p>{__('ui.dashboard.description')}</p>
        <Link href="/profile" className="button">{__('ui.dashboard.view_profile')} <Icon name="arrow" /></Link>
        <img className="emblem" src={emblem} alt="" width="600" height="500" />
      </section>
      {user.canAdmin && (
        <section className="modules">
          <h2>{__('ui.admin.title')}</h2>
          <Link href="/admin/roles" className="panel module">
            {__('ui.nav.roles')} <Icon name="arrow" />
          </Link>
          <Link href="/admin/users" className="panel module">
            {__('ui.nav.users')} <Icon name="arrow" />
          </Link>
        </section>
      )}
    </>
  )
}
