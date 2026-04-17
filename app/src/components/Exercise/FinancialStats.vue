<template>
    <v-card class="w-100">
        <v-card-title>
            Finances
        </v-card-title>
        <v-card-text class="pa-2">
            <v-chip class="ma-1">
                Budget Spent: {{ financialMetrics.budget }}
            </v-chip>
            <v-chip class="ma-1">
                Available Budget: {{ financialMetrics.total }}
            </v-chip>
            <v-chip class="ma-1">
                Estimated Loss: {{ financialMetrics.estimatedLoss }}
            </v-chip>
        </v-card-text>
    </v-card>
</template>
<script setup lang="ts">
interface FinancialMetrics {
    budget: number
    total: number
    estimatedLoss: number
}

const props = withDefaults(defineProps<{
    financialMetrics?: FinancialMetrics
}>(), {
    financialMetrics: () => ({
        budget: 0,
        total: 0,
        estimatedLoss: 0
    })
})
</script>