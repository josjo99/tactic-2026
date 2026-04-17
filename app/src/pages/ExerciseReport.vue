<template>
    <v-sheet class="d-flex flex-column justify-center pa-2" height="100%" width="100%">
        <div class="d-flex flex-row justify-center pa-2" height="100%" width="100%" ref="reportSection">
            <div class="d-flex flex-column ga-4 align-center pa-2">
                <system-stats :system-metrics="metrics?.systemMetrics" />
                <financial-stats :financial-metrics="metrics?.financialMetrics" />
                <operational-stats :operational-metrics="metrics?.operationalMetrics" />
                <response-stats :response-metrics="metrics?.responseMetrics" />
                <time-stats :time-metrics="metrics?.timeMetrics" />
            </div>
            <div class="d-flex flex-column ga-4 align-center pa-2">
                <timeline :timeline="timelineData" />
            </div>
        </div>
        <div class="d-flex flex-row justify-center pa-2" height="100%" width="100%">
            <v-tooltip text="Export Report" location="bottom">
                <template v-slot:activator="{ props }">
                    <v-btn v-bind="props" variant="tonal" @click="handleClick" :loading="isGenerating">
                        <span class="material-symbols-outlined">description</span>
                        <span>Export Report</span>
                    </v-btn>
                </template>
            </v-tooltip>
        </div>
    </v-sheet>
</template>
<script setup lang="ts">
import { ref, watch } from 'vue'
import { useQuery } from "@tanstack/vue-query"
import { useRoute } from "vue-router"
import SystemStats from '@/components/Exercise/SystemStats.vue';
import TimeStats from '@/components/Exercise/TimeStats.vue';
import FinancialStats from '@/components/Exercise/FinancialStats.vue';
import ResponseStats from '@/components/Exercise/ResponseStats.vue';
import OperationalStats from '@/components/Exercise/OperationalStats.vue';
import html2pdf from 'html2pdf.js';
import ExerciseService from '@/services/exerciseService';
import Timeline from '@/components/Timeline.vue';

const route = useRoute()
const id = route.params.id
const reportSection = ref<HTMLElement | null>(null)
const isGenerating = ref(false)
const metrics = ref({})
const timelineData = ref([])

const { data: reportData } = useQuery({
    queryKey: ["reportData", id],
    queryFn: async () => {
        if (id !== "") {
            const response = await ExerciseService.getAfterActionReport({ id })
            console.log(response?.data)
            return response.data
        }
    },
    refetchOnWindowFocus: true,
})

watch(reportData, (newData) => {
    metrics.value = newData?.metrics
    timelineData.value = newData?.timeLineEntries
}, { immediate: true })

watch(isGenerating, () => {
    if (isGenerating.value) {
        downloadPdf()
            .then((val) => {
                console.log("success")
            }).catch((err) => {
                console.log(err)
            }).finally(() => {
                isGenerating.value = false
            })
    }
})

const downloadPdf = async () => {
    // const options = {
    //     margin: 10,
    //     filename: `${id}-exercise-report.pdf`,
    //     image: { type: 'jpeg', quality: 0.98 },
    //     html2canvas: { scale: 2 },
    //     jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
    // }

        const elementWidth = reportSection.offsetWidth
        const elementHeight = reportSection.offsetHeight
        
        // A4 dimensions in mm
        const pdfWidth = 210
        const pdfHeight = 297
        
        // Calculate scale to fit content
        const scale = Math.min(
            (pdfWidth - 20) / (elementWidth * 0.264583), // Convert px to mm
            2 // Max scale
        )
        
        const options = {
            margin: 10,
            filename: `${id}-exercise-report.pdf`,
            image: { type: 'jpeg', quality: 0.98 },
            html2canvas: { 
                scale: 2,
            },
            jsPDF: { 
                unit: 'mm', 
                format: 'a4', 
                orientation: 'portrait' 
            },
            // pagebreak: { 
            //     // mode: ['avoid-all', 'css', 'legacy'],
            //     avoid: ['.v-card', '.v-data-table', 'img']
            // }
        }

    await html2pdf()
        .set(options)
        .from(reportSection.value)
        .save()
}

const handleClick = () => {
    isGenerating.value = true
}
</script>