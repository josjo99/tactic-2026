<template>
  <v-sheet class="fill-height" color="white" style="width: 15vw; overflow-y: auto;" border="e">
    <v-list class="pa-4">
      <v-list-item rounded="lg" class="mb-2" color="primary" variant="tonal">
        <template v-slot:prepend>
          <span class="material-symbols-outlined pr-2">folder_managed</span>
        </template>
        <v-list-item-title class="text-body-2 font-weight-medium">
          Files
        </v-list-item-title>
      </v-list-item>
      <v-list class="pl-6">
        <v-list-item v-for="file in files" :key="file.id" :value="file.file" class="text-body-2 font-weight-medium"
          :color="file.active ? 'primary' : undefined" :class="file.active ? '' : 'text-medium-emphasis'" @click="handleFileItemClick(file)">
          <v-list-item-title>{{ file.name }}</v-list-item-title>
        </v-list-item>
      </v-list>
    </v-list>
  </v-sheet>
</template>

<script setup type="ts">
import { storeToRefs } from 'pinia'
import { useProjectDetailStore } from '@/stores/projectDetail'

const projectDetailsStore = useProjectDetailStore()

const { files } = storeToRefs(projectDetailsStore)

const handleFileItemClick = (item) => {
  projectDetailsStore.setActiveFile({
    name: item.name,
    id: item.id
  })
}

</script>
