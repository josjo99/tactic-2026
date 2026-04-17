<template>
    <v-tooltip text="Gap Assessment" location="bottom">
        <template v-slot:activator="{ props }">
            <v-btn v-bind="props" variant="tonal" @click="handleClick" :loading="isGapAnalysisRunning">
                <span class="material-symbols-outlined">find_in_page</span>
            </v-btn>
        </template>
    </v-tooltip>
</template>
<script setup lang="ts">
import { storeToRefs } from "pinia"
import { useMutation, useQuery, useQueryClient } from "@tanstack/vue-query"
import { ref, computed, watch } from "vue"
import ExerciseService from '@/services/exerciseService';
import { useProjectDetailStore } from '@/stores/projectDetail'

const projectDetailStore = useProjectDetailStore()

const { id } = storeToRefs(projectDetailStore)
const isGapAnalysisRunning = ref(false)
const queryClient = useQueryClient()

const { mutate } = useMutation({
    mutationFn: async (project_id: string) => {
        const response = await ExerciseService.createGapAnalysis({ project_id })
        return response.data
    },
    onSuccess: (data) => {
        if (data.response.status == "success") {
            queryClient.invalidateQueries({
                queryKey: ["fileDetails"]
            })
        }
    },
    onError: (err) => {
        console.log(err)
        // Trigger notification
    },
    onSettled: (data, error) => {
        isGapAnalysisRunning.value = false
    }
})

const handleClick = () => {
    isGapAnalysisRunning.value = true
    mutate(id.value)
}
</script>