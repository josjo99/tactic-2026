<template>
  <footer class="d-flex flex-row flex-shrink-0 px-6 py-2 border-t w-100 align-center justify-center">
    <p class="text-grey-darken-1 text-caption font-weight-regular">
      Word Count: {{ wordCount }} | Last saved: {{ lastSaved }}
    </p>
  </footer>
</template>

<script setup lang="ts">
defineProps({
  wordCount: {
    type: Number,
    default: 0,
  },
  lastSaved: {
    type: String,
    default: 'Never',
  },
})
</script>
