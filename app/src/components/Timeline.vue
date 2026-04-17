<template>
    <v-sheet class="w-100 d-flex flex-column pa-2">
        <div class="text-h6">
            Timeline
        </div>
        <div class="d-flex flex-column pa-2 ga-2">
            <v-card v-for="step in timeline">
                <v-card-title>
                    {{ step.title }}
                </v-card-title>
                <v-card-subtitle>
                    {{ step.eventType }}
                </v-card-subtitle>
                <v-card-text class="pa-4">
                    <p>{{ step.description }}</p>
                    <div class="d-flex flex-column pl-3">
                        <span>Decision</span>
                        <span>{{ step.decision.action }}</span>
                        <span>{{ step.decision.outcome }}</span>
                        <span>{{ step.decision.impact }}</span>
                    </div>
                </v-card-text>
            </v-card>
        </div>
    </v-sheet>
</template>
<script setup lang="ts">

const props = withDefaults(defineProps<{
    timeline?: Array<any>
}>(), {
    timeline: () => ([])
})
</script>