<script lang="ts">
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'
  import Icon from './Icon.svelte'

  type Props = {
    name: string
    label: string
    type?: 'email' | 'password' | 'text'
    autocomplete: 'name' | 'email' | 'username' | 'new-password' | 'current-password'
    minLength?: number
    maxLength?: number
    help?: string
    error?: string
  }

  let { name, label, type = 'text', autocomplete, minLength, maxLength, help, error }: Props = $props()
  let visible = $state(false)
  const { __ } = useTranslations()
  const message = $derived(error ? __('ui.validation.' + error, {}, error) : undefined)
  const describedBy = $derived(
    [help && name + '-help', error && name + '-error'].filter(Boolean).join(' ') || undefined
  )
  const toggle = $derived(
    visible ? __('ui.fields.hide_label', { label }) : __('ui.fields.show_label', { label })
  )
</script>

<div class="field">
  <label for={name}>{label}</label>
  <div class={type === 'password' ? 'password-field' : undefined}>
    <input
      id={name} {name} type={visible ? 'text' : type} required
      {autocomplete} minlength={minLength} maxlength={maxLength}
      aria-invalid={!!error} aria-describedby={describedBy}
    />
    {#if type === 'password'}
      <button
        type="button" aria-controls={name} aria-label={toggle}
        onclick={() => visible = !visible}
      >
        <Icon name={visible ? 'hidden' : 'eye'} />
      </button>
    {/if}
  </div>
  {#if help}<p class="help" id={name + '-help'}>{help}</p>{/if}
  {#if message}<p class="field-error" id={name + '-error'} role="alert">{message}</p>{/if}
</div>
