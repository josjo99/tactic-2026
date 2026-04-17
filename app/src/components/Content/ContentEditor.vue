<template>
  <v-sheet class="flex-grow-1 d-flex flex-column pa-md-8 w-100" style="overflow-y: auto; min-height: 0;">
    <v-textarea :model-value="content" @update:model-value="handleInput" autocomplete="off" autocorrect="off" autocapitalize="off"
      variant="plain" no-resize hide-details placeholder="Start typing..." class="flex-grow-1">
    </v-textarea>
  </v-sheet>
</template>


<script setup lang="ts">
import { useDebounceFn } from '@vueuse/core'

const props = defineProps<{
  content: string
}>()

const emit = defineEmits<{
  'update:content': [value: string]
  'save'
}>()

const debouncedSave = useDebounceFn(() => {
  emit('save')
}, 3000)

const handleInput = (value:string) => {
  emit('update:content', value)
  debouncedSave()
}

</script>
