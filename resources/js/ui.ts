import type { Translator } from '@orionis-framework/vite-plugin/i18n'

export type User = Readonly<{
  name: string
  email: string
  verified: boolean
  canAdmin: boolean
}>

export type SharedProps = {
  appName: string
  user: User | null
}

export const brandMark = '/_orionis/assets/orionis-mark.png'

export function workspaceLinks(user: User, __: Translator['__']) {
  const links = [
    { component: 'Home', href: '/home', title: __('ui.nav.dashboard') },
    { component: 'Profile', href: '/profile', title: __('ui.nav.profile') },
  ]
  if (user.canAdmin) {
    links.push(
      { component: 'Roles', href: '/admin/roles', title: __('ui.nav.roles') },
      { component: 'Users', href: '/admin/users', title: __('ui.nav.users') },
    )
  }
  return links
}
