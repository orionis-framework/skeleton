import { useState } from 'react'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/react'
import Icon from './Icon'

type Props = Readonly<{
  name: string
  label: string
  type?: 'email' | 'password' | 'text'
  autocomplete: 'name' | 'email' | 'username' | 'new-password' | 'current-password'
  minLength?: number
  maxLength?: number
  help?: string
  error?: string
}>

export default function AccountField({
  name, label, type = 'text', autocomplete, minLength, maxLength, help, error,
}: Props) {
  const { __ } = useTranslations()
  const message = error ? __('ui.validation.' + error, {}, error) : undefined
  const [visible, setVisible] = useState(false)
  const describedBy = [help && name + '-help', error && name + '-error'].filter(Boolean).join(' ') || undefined
  const toggle = visible ? __('ui.fields.hide_label', { label }) : __('ui.fields.show_label', { label })
  return (
    <div className="field">
      <label htmlFor={name}>{label}</label>
      <div className={type === 'password' ? 'password-field' : undefined}>
        <input
          id={name} name={name} type={visible ? 'text' : type} required
          autoComplete={autocomplete} minLength={minLength} maxLength={maxLength}
          aria-invalid={!!error} aria-describedby={describedBy}
        />
        {type === 'password' && (
          <button
            type="button" aria-controls={name} aria-label={toggle}
            onClick={() => setVisible(current => !current)}
          >
            <Icon name={visible ? 'hidden' : 'eye'} />
          </button>
        )}
      </div>
      {help && <p className="help" id={name + '-help'}>{help}</p>}
      {message && <p className="field-error" id={name + '-error'} role="alert">{message}</p>}
    </div>
  )
}
