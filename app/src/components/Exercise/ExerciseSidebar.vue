<template>
  <v-sheet class="bg-white dark:bg-[#18222e]" style="width: 45vw; border-left: 1px solid #e2e8f0;">
    <div class="d-flex flex-column h-100">
      <!-- Header - Fixed height -->
      <div class="flex-shrink-0 pa-3">
        <ChatHeader :name="assistantName" :status="assistantStatus" />
      </div>

      <!-- Messages - Fill remaining space -->
      <div class="overflow-y-auto pa-2" style="height: 70%;">
        <ChatMessage v-for="(message, index) in messageHistory" :key="index" :message="message" />
      </div>

      <!-- Input - Fixed height -->
      <div class="flex-shrink-0 pa-2">
        <ChatInput v-model="newMessage" @send="sendMessage" />
      </div>
      <div class="d-flex flex-row ga-2 pa-2">
        <v-card v-for="messageOption in messageOptions">
          <v-card-text class="pa-2">
            {{ messageOption.option_id }}. {{ messageOption.action }}. Estimated {{ messageOption.estimated_time }} 
          </v-card-text>
        </v-card>
      </div>
    </div>
  </v-sheet>
</template>


<script setup lang="ts">
import { ref, inject, watch } from 'vue'
import { storeToRefs } from "pinia"
import { useMutation, useQueryClient } from '@tanstack/vue-query'
import ChatHeader from '@/components/Exercise/ExerciseHeader.vue'
import ChatMessage from '@/components/Exercise/ExerciseMessage.vue'
import ChatInput from '@/components/Exercise/ExerciseInput.vue'
import ExerciseService from '@/services/exerciseService'
import { useExerciseStore } from '@/stores/exerciseStore'
import { useProjectDetailStore } from '@/stores/projectDetail'

const exerciseStore = useExerciseStore()
const projectDetailStore = useProjectDetailStore()
const { id } = storeToRefs(projectDetailStore)
const { currentPhase, timelinePhases, messageHistory, metrics, decisions } = storeToRefs(exerciseStore)

const assistantName = ref('Lisa (AI Agent)')
const assistantStatus = ref('Online')
const newMessage = ref('')
const queryClient = useQueryClient()
const messageOptions = ref([])
const chatHistory = ref(messageHistory.value)

const { mutate } = useMutation({
  mutationFn: async (message?: any[]) => {
    assistantStatus.value = "Typing..."
    const data = {
      project_id: id.value,
      game_state: {
        phase: timelinePhases.value[currentPhase.value],
        metrics: metrics.value
      },
      recent_decisions: decisions.value,
      message_history: messageHistory.value,
      message: message
    }
    const response = await ExerciseService.sendMessage(data)
    return response.data
  },
  onSuccess: (data) => {
    const response = data.response
    const narrative = response.narrative
    const systemResponse = narrative.situation_description
    const message = {
      text: systemResponse,
      isUser: false,
    }
    messageHistory.value.push(message)
    messageOptions.value = response.narrative.response_options
    const responseMetrics = response.game_state_update.metrics
    const updatedMetrics = metrics.value
    Object.entries(responseMetrics).forEach(([metricKey, metricValue]) => {
      Object.entries(metricValue).forEach(([key, value]) => {
        if (value !== null) {
          updatedMetrics[metricKey][key] = value
        }
      })
    })
    exerciseStore.updateMetrics(updatedMetrics)
    exerciseStore.updateTimelineEntries(response.game_state_update.timeline_entry)
    assistantStatus.value = "Online"
  },
  onError: (err) => {
    console.log(err)
    // Trigger notification
    assistantStatus.value = "Offline"
  },
})
const sendMessage = () => {
  if (newMessage.value.trim()) {
    const message = {
      text: newMessage.value,
      isUser: true,
      // includeInMessageHistory: true
    }
    mutate(message)
    chatHistory.value.push(message)
    newMessage.value = ''
  }
}
</script>
