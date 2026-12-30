<script lang="ts">
const paths = {
  arrow: 'M4 12h16m-7-7 7 7-7 7',
  external: 'M6 18 18 6M6 6h12v12',
  book: 'M12 6C9 4 6 4 2 5v14c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1v14',
  layers: 'm12 3 10 5-10 5L2 8l10-5Zm-10 9 10 5 10-5M2 16l10 5 10-5',
  terminal: 'm4 6 6 6-6 6m9 0h7',
  copy: 'M9 9h11v12H9zM5 15H3V3h11v2',
  eye: 'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Zm13 0a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  hidden: 'M3 3l18 18M10 5.2A9 9 0 0 1 12 5c6.5 0 10 7 10 7s-.8 1.6-2.5 3.4M6 7C3.4 9.2 2 12 2 12s3.5 7 10 7c1.7 0 3.2-.5 4.5-1.2M10 10a3 3 0 0 0 4 4',
  github: 'M9 21.5v-3c0-1 .1-1.5.6-2-3.4-.4-6.1-1.8-6.1-6.2 0-1.3.5-2.5 1.4-3.4-.3-.8-.6-2.2.1-3.7 0 0 1.3-.4 4 1.4a13 13 0 0 1 6 0c2.7-1.8 4-1.4 4-1.4.7 1.5.4 2.9.1 3.7.9.9 1.4 2.1 1.4 3.4 0 4.4-2.7 5.8-6.1 6.2.5.5.6 1 .6 2v3M9 20c-5 1.6-4.6-2.6-7-3',
}
</script>

<script setup lang="ts">
defineProps<{ name: keyof typeof paths }>()
</script>

<template>
  <svg
    width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"
    fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"
  >
    <path :d="paths[name]" />
  </svg>
</template>
