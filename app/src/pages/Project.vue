<script setup lang="ts">
import { useQuery, useQueryClient } from '@tanstack/vue-query'
import { useRoute } from 'vue-router'
import { watch, provide, ref } from 'vue'
import { storeToRefs } from 'pinia'
import ProjectSidebar from '@components/ProjectSidebar.vue'
import ExerciseEditor from '@components/ExerciseEditor.vue'
import ChatSidebar from '@/components/Exercise/ExerciseSidebar.vue'
import ProjectService from '@services/projectService'
import { useProjectDetailStore } from '@/stores/projectDetail'
import FileService from '@services/fileService'
import ExerciseService from '@/services/exerciseService'

const route = useRoute()
const projectDetailsStore = useProjectDetailStore()
const { id, name, conversation_id, activeTask } = storeToRefs(projectDetailsStore)
const queryClient = useQueryClient()

provide('name', name)
provide('conversation_id', conversation_id)
provide('project_id', id)

const { data: project } = useQuery({
  queryKey: ['projectDetails'],
  queryFn: async () => {
    const params = { id: route.params.id }
    const response = await ProjectService.getProjectDetails(params)
    return response.data
  },
  refetchOnWindowFocus: true
})

const { data: files } = useQuery({
  queryKey: ['fileDetails', project],
  queryFn: async () => {
    const params = { project: route.params.id }
    const response = await FileService.getFiles(params)
    return response.data
  },
  refetchOnWindowFocus: true
})

watch(project, (newData) => {
  if (newData) {
    projectDetailsStore.setProjectId(newData.id)
    projectDetailsStore.setProjectName(newData.name)
    projectDetailsStore.setConversationId(newData.conversation_id)
  }
}, { immediate: true })

watch(files, (newFiles) => {
  if (newFiles) {
    projectDetailsStore.setProjectFiles(newFiles.files)
  }
}, { immediate: true })

</script>

<template>
  <v-sheet class="d-flex flex-row h-100 pa-4 flex-fill">
    <ProjectSidebar />
    <ExerciseEditor />
  </v-sheet>
</template>
