<template>
  <div class="d-flex align-start ga-2 pa-2" :class="messageStyle">
    <v-avatar size="32" :color="avatarColor" class="flex-shrink-0 pt-3">
      <span class="material-symbols-filled">
        {{ message.isUser ? 'person': 'assistant'}}
      </span>
    </v-avatar>

    <v-sheet :color="bubbleColor" class="pa-3 rounded-lg" :class="senderStyle" elevation="0">
      <p class="text-body-2" :class="textColor">{{ message.text }}</p>
    </v-sheet>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import type { PropType } from 'vue'
import { Message } from '@utils/types'

const props = defineProps({
  message: {
    type: Object as PropType<Message>,
    required: true,
  },
  messageKey: {
    type: Number,
    required: true,
  },
})

const bubbleColor = computed(() => {
  return props.message.isUser ? "#d4edbc" : "#bfe1f6"
})

const messageStyle = computed(() => {
  return props.message.isUser === true ? 'flex-row-reverse' : ''
})

const senderStyle = computed(() => {
  return props.message.isUser === true ? 'rounded-tl-none' : 'rounded-tr-none'
})
</script>
