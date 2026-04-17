<template>
    <v-card class="w-100">
        <v-card-title>
            Response
        </v-card-title>
        <v-card-text class="pa-2">
            <v-chip class="ma-1" :color="getBackupsViableColor">
                Viable Backups Available: {{ responseMetrics.backupsViable ? "Yes" : "No" }}
            </v-chip>
            <v-chip class="ma-1" :color="getEvidencePreservationColor">
                Evidence Preserved: {{ responseMetrics.evidencePreservation ? "Yes" : "No" }}
            </v-chip>
            <v-chip class="ma-1" :color="getIncidentReportedColor">
                Incident Reported: {{ responseMetrics.incidentReported ? "Yes" : "No"}}
            </v-chip>
            <v-chip class="ma-1" :color="getPaymentsColor">
                Payments Made: {{ responseMetrics.payments ? "Yes" : "No"}}
            </v-chip>
        </v-card-text>
    </v-card>
</template>
<script setup lang="ts">
import { computed } from "vue"

interface ResponseMetrics {
    backupsViable: boolean,
    evidencePreservation: boolean,
    incidentReported: boolean,
    payments: boolean
}

const props = withDefaults(defineProps<{
    responseMetrics?: ResponseMetrics
}>(), {
    responseMetrics: () => ({
        backupsViable: false,
        evidencePreservation: false,
        incidentReported: false,
        payments: false
    })
})

const getBackupsViableColor = computed(() => props.responseMetrics.backupsViable ? "green" : "red")
const getEvidencePreservationColor = computed(() => props.responseMetrics.evidencePreservation ? "green" : "red")
const getIncidentReportedColor = computed(() => props.responseMetrics.incidentReported ? "green" : "red")
const getPaymentsColor = computed(() => props.responseMetrics.payments ? "red" : "green")


</script>