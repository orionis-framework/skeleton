<script setup lang="ts">
import { computed, ref } from 'vue'
import { useTranslations } from '@orionis-framework/vite-plugin/i18n/vue'
import Icon from './Icon.vue'

const { name, label, type = 'text', autocomplete, minLength, maxLength, help, error } = defineProps<{
  name: string
  label: string
  type?: 'email' | 'password' | 'text'
  autocomplete: 'name' | 'email' | 'username' | 'new-password' | 'current-password'
  minLength?: number
  maxLength?: number
  help?: string
  error?: string
}>()

const visible = ref(false)
const { __ } = useTranslations()
const message = computed(() => error ? __('ui.validation.' + error, {}, error) : undefined)
const describedBy = computed(() =>
  [help && name + '-help', error && name + '-error'].filter(Boolean).join(' ') || undefined
)
const toggle = computed(() =>
  visible.value ? __('ui.fields.hide_label', { label }) : __('ui.fields.show_label', { label })
)
</script>

<template>
  <div class="field">
    <label :for="name">{{ label }}</label>
    <div :class="{ 'password-field': type === 'password' }">
      <input
        :id="name" :name="name" :type="visible ? 'text' : type" required
        :autocomplete="autocomplete" :minlength="minLength" :maxlength="maxLength"
        :aria-invalid="!!error" :aria-describedby="describedBy"
      />
      <button
        v-if="type === 'password'" type="button" :aria-controls="name"
        :aria-label="toggle" @click="visible = !visible"
      >
        <Icon :name="visible ? 'hidden' : 'eye'" />
      </button>
    </div>
    <p v-if="help" class="help" :id="name + '-help'">{{ help }}</p>
    <p v-if="message" class="field-error" :id="name + '-error'" role="alert">{{ message }}</p>
  </div>
</template>
