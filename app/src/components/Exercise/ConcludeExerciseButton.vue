<template>
    <v-btn v-bind="props" variant="tonal" @click="handleClick" :loading="isGameEnding" width="fit-content">
        End Exercise
    </v-btn>
</template>
<script setup lang="ts">
import { storeToRefs } from "pinia"
import { useMutation } from "@tanstack/vue-query"
import { ref } from "vue"
import { useRouter } from "vue-router"
import { useExerciseStore } from '@/stores/exerciseStore'
import { useProjectDetailStore } from "@/stores/projectDetail";
import ExerciseService from "@/services/exerciseService";

const router = useRouter()
const exerciseStore = useExerciseStore()
const projectDetailStore = useProjectDetailStore()

const { id } = storeToRefs(projectDetailStore)
const { timeLineEntries, metrics } = storeToRefs(exerciseStore)

const isGameEnding = ref(false)

const { mutate } = useMutation({
    mutationFn: async ({ timeLineEntries, metrics }: { timeLineEntries: Array<any>, metrics: Object }) => {
        isGameEnding.value = true
        if (id.value !== "") {
            const response = await ExerciseService.createAfterActionReport({ project: id.value, timeLineEntries: timeLineEntries, metrics: metrics })
            return response.data
        }
    },
    onSuccess: (data) => {
        router.push({ path: `/exercise-report/${id.value}` })
    },
    onError: (err) => {
        console.log(err)
    },
    onSettled: (data, error) => {
        isGameEnding.value = false
    }
})

const handleClick = () => {
    mutate({ timeLineEntries: timeLineEntries.value, metrics: metrics.value })
}
</script>