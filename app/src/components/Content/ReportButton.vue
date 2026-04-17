<template>
    <v-tooltip text="View Report" location="bottom">
        <template v-slot:activator="{ props }">
            <v-btn v-bind="props" variant="tonal" @click="handleClick">
                <span class="material-symbols-outlined">description</span>
            </v-btn>
        </template>
    </v-tooltip>
</template>
<script setup lang="ts">
import { useRouter } from "vue-router"
import { useProjectDetailStore } from "@/stores/projectDetail"
import { storeToRefs } from "pinia"

const router = useRouter()
const projectDetailStore = useProjectDetailStore()

const { id } = storeToRefs(projectDetailStore)

const handleClick = () => {
    router.push({ path: `/exercise-report/${id.value}`})
}
</script>