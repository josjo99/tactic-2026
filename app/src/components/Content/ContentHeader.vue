<template>
  <v-toolbar color="white" elevation="3" class="flex-shrink-0 px-6" style="border-bottom: 1px solid #e2e8f0;">
    <div class="d-flex flex-wrap align-center ga-2">
      <span class="text-grey-darken-1 text-body-2 font-weight-bold text-decoration-none">
        {{ projectName }}
      </span>
      <span class="text-grey text-body-2 font-weight-medium">
        /
      </span>
      <span class="text-body-2 font-weight-medium">
        {{ fileName }}
      </span>
    </div>

    <v-spacer></v-spacer>
    <v-container class="d-flex flex-row-reverse ga-2" width="fit-content">
      <view-report-button />
      <exercise-start-button />
      <exercise-generation-button />
      <gap-analysis-button />
    </v-container>
  </v-toolbar>
</template>

<script setup lang="ts">
import ExerciseGenerationButton from './ExerciseGenerationButton.vue';
import GapAnalysisButton from './GapAnalysisButton.vue';
import ExerciseStartButton from './ExerciseStartButton.vue';
import ViewReportButton from './ReportButton.vue'

const props = defineProps({
  projectName: {
    type: String,
    required: true,
  },
  fileName: {
    type: String,
    required: true,
  },
})

defineEmits(['save', 'share', 'export', 'settings'])
</script>
