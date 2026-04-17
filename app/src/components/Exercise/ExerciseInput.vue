<template>
  <div class="flex-shrink-0 pa-4 border-t border-slate-200 dark:border-slate-800">
    <v-text-field :model-value="modelValue" @update:model-value="$emit('update:modelValue', $event)"
      @keyup.enter="$emit('send')" placeholder="Type a message..." variant="solo-filled" density="comfortable"
      hide-details rounded="lg" bg-color="grey-lighten-4">
      <template v-slot:prepend-inner>
        <v-btn icon variant="text" size="small" color="grey-darken-1" @click="$emit('attach')">
          <span class="material-symbols-outlined">add</span>
        </v-btn>
      </template>
      <template v-slot:append-inner>
        <v-btn icon variant="text" size="small" color="primary" @click="$emit('send')">
          <span class="material-symbols-outlined">send</span>
        </v-btn>
      </template>
    </v-text-field>
  </div>
</template>

<script setup lang="ts">
defineProps({
  modelValue: {
    type: String,
    default: '',
  },
})

defineEmits(['update:modelValue', 'send', 'attach'])
</script>
