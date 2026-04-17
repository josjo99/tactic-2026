<template>
    <v-sheet class="bg-white dark:bg-[#18222e] pa-4" style="width: 50vw">
        <div class="d-flex flex-column ga-4 align-center pa-2">
            <system-stats :system-metrics="metrics.systemMetrics" />
            <financial-stats :financial-metrics="metrics.financialMetrics" />
            <operational-stats :operational-metrics="metrics.operationalMetrics" />
            <response-stats :response-metrics="metrics.responseMetrics" />
            <time-stats :time-metrics="metrics.timeMetrics" />
        </div>
    </v-sheet>
</template>
<script setup lang="ts">
import { useExerciseStore } from '@/stores/exerciseStore';
import { storeToRefs } from 'pinia'
import SystemStats from './SystemStats.vue';
import FinancialStats from './FinancialStats.vue';
import OperationalStats from './OperationalStats.vue';
import ResponseStats from './ResponseStats.vue';
import TimeStats from './TimeStats.vue';

const exerciseStore = useExerciseStore()
const { metrics } = storeToRefs(exerciseStore)

</script>