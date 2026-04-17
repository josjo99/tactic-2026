<template>
  <button
    class="p-2 text-slate-600 dark:text-slate-300 rounded-md hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors"
    @click="$emit('click')"
  >
    <span class="material-symbols-outlined text-xl">{{ icon }}</span>
  </button>
</template>

<script setup type="ts">
defineProps({
  icon: {
    type: String,
    required: true
  }
})

defineEmits(['click'])
</script>
