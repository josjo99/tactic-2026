<script setup lang="ts">
import { useQuery, useQueryClient } from '@tanstack/vue-query'
import { useRoute } from 'vue-router'
import { watch, computed, provide, ref } from 'vue'
import { storeToRefs } from 'pinia'
import ExerciseSidebar from '@/components/Exercise/ExerciseSidebar.vue'
import CurrentStats from '@/components/Exercise/CurrentStats.vue'
import ProjectService from '@services/projectService'
import { useProjectDetailStore } from '@/stores/projectDetail'
import { useExerciseStore } from '@/stores/exerciseStore'
import FileService from '@services/fileService'
import ConcludeExerciseButton from '@/components/Exercise/ConcludeExerciseButton.vue'

const route = useRoute()
const projectDetailsStore = useProjectDetailStore()
const exerciseStore = useExerciseStore()
const { id, name, files } = storeToRefs(projectDetailsStore)

const { data: project } = useQuery({
  queryKey: ['projectDetails'],
  queryFn: async () => {
    const params = { id: route.params.id }
    const response = await ProjectService.getProjectDetails(params)
    return response.data
  },
  refetchOnWindowFocus: true
})

watch(project, (newData) => {
  if (newData) {
    projectDetailsStore.setProjectId(newData.id)
    projectDetailsStore.setProjectName(newData.name)
  }
}, { immediate: true })

const { data: fileData } = useQuery({
  queryKey: ['fileDetails', project],
  queryFn: async () => {
    const params = { project: route.params.id }
    const response = await FileService.getFiles(params)
    return response.data
  },
  refetchOnWindowFocus: true
})

watch(fileData, (newFiles) => {
  if (newFiles) {
    projectDetailsStore.setProjectFiles(newFiles.files)
  }
}, { immediate: true })

const { data: contentData } = useQuery({
  queryKey: ['contentData', id, files],
  queryFn: async () => {
    if (id.value !== "" && files.value.length > 0) {
      const exerciseFile = files.value.find((file) => file.file_type == 6)
      const params = { project: id.value, file: exerciseFile.id }
      const response = await FileService.getFileContent(params)
      return response.data
    }
  },
  refetchOnWindowFocus: false,
  enabled: computed(() => files.value.length >= 0 && id.value !== "")
})

watch(contentData, (newData) => {
  const exerciseContent = JSON.parse(newData.content)
  exerciseStore.updateBaseTimeline(exerciseContent)
  exerciseStore.updateTimelinePhases(exerciseContent.phases)
  exerciseStore.updateCurrentPhase(0)
  exerciseStore.updateTimelinePhases(exerciseContent.phases[0])
  exerciseStore.updateMessageHistory({ text: exerciseContent.phases[0].events[0].event_description, isUser: false })
  exerciseStore.updateMetrics(exerciseContent.initial_metrics)
})
</script>

<template>
  <v-sheet class="d-flex flex-row" height="100%" maxHeight="100%" width="100%">
    <div class="d-flex flex-column justify-center align-center">
      <CurrentStats />
      <conclude-exercise-button />
    </div>
    <ExerciseSidebar />
  </v-sheet>
</template>
