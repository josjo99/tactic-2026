<template>
    <v-tooltip text="Start Exercise" location="bottom">
        <template v-slot:activator="{ props }">
            <v-btn v-bind="props" variant="tonal" @click="handleClick">
                <span class="material-symbols-filled">
                    play_arrow
                </span>
            </v-btn>
        </template>
    </v-tooltip>
</template>
<script setup lang="ts">
import { storeToRefs } from "pinia"
import { useQuery } from "@tanstack/vue-query"
import { ref, computed, watch } from "vue"
import { useRouter } from "vue-router"
import FileService from "@/services/fileService";
import { useExerciseStore } from '@/stores/exerciseStore'
import { useProjectDetailStore } from "@/stores/projectDetail";

const exerciseStore = useExerciseStore()
const projectDetailStore = useProjectDetailStore()
const router = useRouter()

const { files, id } = storeToRefs(projectDetailStore)

const isGameStarting = ref(false)

const { data: contentData } = useQuery({
    queryKey: ['contentData', isGameStarting, id],
    queryFn: async () => {
        if (id.value !== "" && files.value.length > 0) {
            const exerciseFile = files.value.find((file) => file.file_type == 6)
            const params = { project: id.value, file: exerciseFile.id }
            const response = await FileService.getFileContent(params)
            return response.data
        }
    },
    refetchOnWindowFocus: false,
    enabled: computed(() => id.value !== "" && isGameStarting.value)
})

watch(contentData, (newData) => {
    exerciseStore.resetStore()
    isGameStarting.value = false
    router.push({ path: `/exercise/${id.value}` })
})

const handleClick = () => {
    isGameStarting.value = true
}
</script>