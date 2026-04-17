<template>
    <v-card class="w-100">
        <v-card-title>
            Operations
        </v-card-title>
        <v-card-text class="pa-2">
            <v-chip class="ma-1">
                Critical Systems Down: {{ operationalMetrics.criticalDown }}
            </v-chip>
            <v-chip class="ma-1">
                Deadlines Missed: {{ operationalMetrics.deadlinesMissed }}
            </v-chip>
            <v-chip class="ma-1">
                Compliance Violations: {{ operationalMetrics.complianceViolations }}
            </v-chip>
        </v-card-text>
    </v-card>
</template>
<script setup lang="ts">
interface OperationalMetrics {
    criticalDown: number
    deadlinesMissed: number
    complianceViolations: number
}

const props = withDefaults(defineProps<{
    operationalMetrics?: OperationalMetrics
}>(), {
    operationalMetrics: () => ({
        criticalDown: 0,
        deadlinesMissed: 0,
        complianceViolations: 0,
    })
})
</script>