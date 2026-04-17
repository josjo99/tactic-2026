<template>
  <a
    href="#"
    class="block text-sm font-medium py-2 px-3 transition-colors"
    :class="linkClasses"
    @click.prevent="$emit('click')"
  >
    {{ file.name }}
  </a>
</template>

<script setup type="ts">
import { computed } from 'vue'

const props = defineProps({
  file: {
    type: Object,
    required: true
  },
  isActive: {
    type: Boolean,
    default: false
  }
})

defineEmits(['click'])

const linkClasses = computed(() => {
  return props.isActive
    ? 'text-primary dark:text-primary-300'
    : 'text-slate-500 dark:text-slate-400 hover:text-primary dark:hover:text-primary-300'
})
</script>
