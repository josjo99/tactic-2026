<template>
  <v-toolbar color="white" elevation="0" class="flex-shrink-0 dark:bg-[#18222e]"
    style="border-bottom: 1px solid #e2e8f0;">
    <div class="d-flex align-center ga-3">
      <v-badge dot location="bottom right" color="success" bordered>
        <v-avatar size="32" color="teal-lighten-1">
          <span class="material-symbols-outlined text-white">auto_awesome</span>
        </v-avatar>
      </v-badge>
      <div class="d-flex flex-column">
        <h2 class="text-body-2 font-weight-semibold text-slate-900 dark:text-white">
          {{ props.name }}
        </h2>
        <p class="text-caption text-slate-500 dark:text-slate-400">
          {{ props.status }}
        </p>
      </div>
      <div class="d-flex flex-column">
      </div>
    </div>
  </v-toolbar>
</template>


<script setup lang="ts">
import { inject, ref, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { useProjectDetailStore } from '@/stores/projectDetail'

const props = defineProps({
  name: {
    type: String,
    required: true,
  },
  status: {
    type: String,
    default: 'Offline',
  },
})
const project_id = inject('project_id')
const projectDetailStore = useProjectDetailStore()
const { activeFile } = storeToRefs(projectDetailStore)


</script>
