<template>
  <v-container fluid class="fill-height d-flex flex-column pa-0 bg-white dark:bg-[#18222e]"
    style="width: 85vw; flex-shrink: 0; overflow-y: auto; border-left: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0;">
    <ContentHeader :projectName="projectName" :fileName="activeFile.name" @share="handleShare" @export="handleExport"
      @settings="handleSettings" />

    <ContentEditor v-model:content="content" @save="handleSave" />

    <ContentFooter :wordCount="wordCount" :lastSaved="lastSaved" />
  </v-container>
</template>


<script setup lang="ts">
import { ref, inject, watch, computed } from 'vue'
import { useQuery, useMutation } from '@tanstack/vue-query'
import ContentHeader from '@/components/Content/ContentHeader.vue'
import ContentEditor from '@/components/Content/ContentEditor.vue'
import ContentFooter from '@/components/Content/ContentFooter.vue'
import FileService from '@/services/fileService'
import { storeToRefs } from 'pinia'
import { useProjectDetailStore } from '@/stores/projectDetail'

const projectDetailStore = useProjectDetailStore()
const projectName = inject('name')
const { id, activeFile } = storeToRefs(projectDetailStore)
const wordCount = ref(128)
const lastSaved = ref('3 minutes ago')
const isSaving = ref(false)

const content = ref('Start Typing...')

const { data: contentData } = useQuery({
  queryKey: ['contentData', computed(() => activeFile.value.id), id],
  queryFn: async () => {
    if (id.value !== "" && activeFile.value.id !== "") {
      const params = { project: id.value, file: activeFile.value.id }
      const response = await FileService.getFileContent(params)
      return response.data
    }
  },
  refetchOnWindowFocus: false,
  enabled: computed(() => id.value !== "" && activeFile.value.id !== "")
})

const { mutate } = useMutation({
  mutationFn: async ({ file_id, content }: { file_id: string, content: string }) => {
    if (id.value !== "" && file_id !== "" && content !== "") {
      const response = await FileService.updateFileContent({ project: id.value, file: file_id }, content)
      return response.data  
    }
  },
  onSuccess: () => {
    isSaving.value = false
  },
  onError: (err) => {
    isSaving.value = false
    console.log(err)
  },
})

watch(contentData, (newData) => {
  if (newData && !isSaving.value) {
    content.value = newData?.content
  }
}, { deep: true, immediate: true })

const handleSave = () => {
  isSaving.value = true
  mutate({ file_id: activeFile.value.id, content: content.value })
}

const handleShare = () => {
  console.log('Opening share dialog...')
}

const handleExport = () => {
  console.log('Exporting document...')
}

const handleSettings = () => {
  console.log('Opening settings...')
}
</script>
