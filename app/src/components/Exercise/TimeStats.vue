<template>
    <v-card class="w-100">
        <v-card-title>
            Time
        </v-card-title>
        <v-card-text class="pa-2">
            <v-chip class="ma-1">
                Time Elapsed: {{ timeMetrics.elapsed }}
            </v-chip>
            <v-chip class="ma-1">
                Time to Containment: {{ timeMetrics.toContainment }}
            </v-chip>
            <v-chip class="ma-1">
                Time to Detection: {{ timeMetrics.toDetection }}
            </v-chip>
            <v-chip class="ma-1">
                Time to Recovery: {{ timeMetrics.toRecovery }}
            </v-chip>
        </v-card-text>
    </v-card>
</template>
<script setup lang="ts">
interface TimeMetrics {
    elapsed: number
    toContainment: number
    toDetection: number
    toRecovery: number
}

const props = withDefaults(defineProps<{
    timeMetrics?: TimeMetrics
}>(), {
    timeMetrics: () => ({
        elapsed: 0,
        toContainment: 0,
        toDetection: 0,
        toRecovery: 0
    })
})
</script>