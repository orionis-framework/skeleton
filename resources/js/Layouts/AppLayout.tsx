import { Link, usePage } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import type { ReactNode } from 'react'
import Icon from '../Components/Icon'
import { brandMark, workspaceLinks, type SharedProps } from '../ui'

export default function AppLayout({ children }: Readonly<{ children: ReactNode }>) {
  const { component, props: { appName, user }, flash } = usePage<SharedProps>()
  const { __ } = useTranslations()

  return (
    <div className="shell">
      <a href="#content" className="skip-link">{__('ui.nav.skip', {}, 'Skip to content')}</a>
      <header>
        <div className="wrap bar">
          <Link href="/" className="brand">
            <img src={brandMark} alt="" width="38" height="38" />
            {appName || 'Orionis'}
          </Link>
          {user ? (
            <div className="account">
              <span>{user.name}</span>
              <Link href="/logout" method="post" as="button" className="button secondary">
                {__('ui.nav.sign_out')}
              </Link>
            </div>
          ) : (
            <nav aria-label={__('ui.nav.resources', {}, 'Resources')}>
              <a href="https://docs.orionis-framework.com/" target="_blank" rel="noopener noreferrer">
                <Icon name="book" /> {__('ui.nav.documentation', {}, 'Documentation')}
              </a>
              <a href="https://github.com/orionis-framework/framework" target="_blank" rel="noopener noreferrer">
                <Icon name="github" /> GitHub
              </a>
            </nav>
          )}
        </div>
        {user && (
          <nav className="wrap tabs" aria-label={__('ui.nav.workspace')}>
            {workspaceLinks(user, __).map(link => (
              <Link key={link.href} href={link.href} aria-current={component === link.component ? 'page' : undefined}>
                {link.title}
              </Link>
            ))}
          </nav>
        )}
      </header>
      <main id="content" className="wrap" tabIndex={-1}>
        {typeof flash?.notice === 'string' && <output className="success">{flash.notice}</output>}
        {typeof flash?.error === 'string' && <p role="alert" className="alert">{flash.error}</p>}
        {children}
      </main>
      <footer>
        <div className="wrap bar">
          <span>Orionis Framework · {__('ui.nav.license', {}, 'MIT License')}</span>
          <span>Python <span aria-hidden="true">·</span> Inertia <span aria-hidden="true">·</span> React</span>
        </div>
      </footer>
    </div>
  )
}
