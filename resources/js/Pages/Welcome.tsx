import { Head, Link } from '@inertiajs/react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import { useEffect, useState } from 'react'
import emblem from '../../css/orionis.svg?no-inline'
import Icon from '../Components/Icon'
import type { User } from '../ui'

type Props = Readonly<{ user: User | null, frameworkVersion: string }>

function Command() {
  const { __ } = useTranslations()
  const command = 'uv run orionis list'
  const [result, setResult] = useState<'copied' | 'failed' | null>(null)

  useEffect(() => {
    if (!result) return
    const timer = setTimeout(() => setResult(null), 2600)
    return () => clearTimeout(timer)
  }, [result])

  async function copy() {
    try {
      await navigator.clipboard.writeText(command)
      setResult('copied')
    } catch {
      setResult('failed')
    }
  }

  return (
    <div className="panel resource command">
      <span className="symbol"><Icon name="terminal" /></span>
      <h3>Orionis CLI</h3>
      <button type="button" onClick={copy} aria-label={__('ui.welcome.copy')}>
        <Icon name="copy" />
      </button>
      <code>{command}</code>
      <output>{result && (result === 'copied' ? __('ui.welcome.copied') : __('ui.welcome.copy_failed'))}</output>
    </div>
  )
}

export default function Welcome({ user, frameworkVersion }: Props) {
  const { __ } = useTranslations()
  const resources = [
    {
      href: 'https://react.dev/learn',
      icon: 'book',
      title: __('ui.welcome.learn', { adapter: 'React' }),
      text: __('ui.welcome.component'),
    },
    {
      href: 'https://inertiajs.com/',
      icon: 'layers',
      title: 'Inertia.js',
      text: __('ui.welcome.routing'),
    },
  ] as const

  return (
    <>
      <Head title={__('ui.welcome.title')} />
      <section className="hero welcome">
        <div className="intro">
          <p className="stack">Orionis v{frameworkVersion} <span>×</span> React</p>
          <h1>{__('ui.welcome.heading')} <em>{__('ui.welcome.emphasis')}</em></h1>
          <p className="subtitle">
            {__('ui.welcome.description', { adapter: 'React' })}
          </p>
          <div className="actions">
            <Link href={user ? '/home' : '/login'} className="button">
              {user ? __('ui.nav.to_dashboard') : __('ui.login.submit')} <Icon name="arrow" />
            </Link>
            <Link href={user ? '/profile' : '/sign-up'} className="button secondary">
              {user ? __('ui.profile.title') : __('ui.welcome.sign_up')}
            </Link>
          </div>
        </div>
        <img className="emblem" src={emblem} alt="" width="600" height="500" fetchPriority="high" />
      </section>
      <section className="modules">
        <h2>{__('ui.welcome.resources')}</h2>
        {resources.map(({ href, icon, title, text }) => (
          <a key={href} href={href} target="_blank" rel="noopener noreferrer" className="panel resource">
            <span className="symbol"><Icon name={icon} /></span>
            <h3>{title}</h3>
            <Icon name="external" />
            <p>{text}</p>
          </a>
        ))}
        <Command />
      </section>
    </>
  )
}
