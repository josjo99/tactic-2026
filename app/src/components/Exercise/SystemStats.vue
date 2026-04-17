<template>
    <v-card class="w-100">
        <v-card-title>
            Systems
        </v-card-title>
        <v-card-text class="pa-2">
            <v-chip class="ma-1">
                Compromised: {{ systemMetrics.compromised }}
            </v-chip>
            <v-chip class="ma-1">
                Total: {{ systemMetrics.total }}
            </v-chip>
        </v-card-text>
    </v-card>
</template>
<script setup lang="ts">
interface SystemMetrics {
    compromised: number
    total: number
    progress: number
}

const props = withDefaults(defineProps<{
    systemMetrics?: SystemMetrics
}>(), {
    systemMetrics: () => ({
        compromised: 0,
        total: 0,
        progress: 0
    })
})
</script>