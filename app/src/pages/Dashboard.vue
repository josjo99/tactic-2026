<script setup lang="ts">
import { useQuery } from '@tanstack/vue-query'
import { useRoute } from 'vue-router'
import { watch, ref, computed } from 'vue'
import type { Ref } from 'vue'
import { storeToRefs } from 'pinia'
import NewProjectForm from '@/components/NewProjectForm.vue'
import ProjectService from '@/services/projectService'
import ProjectInterface from '@utils/types'
import { millisecondsToTime } from "@utils/functions"

const currentPage = ref(1)
const currentItemsPerPage = ref(7)
const headers = ref([
    {
        title: "Name",
        key: "name",
        sortable: true
    },
    {
        title: "Created At",
        key: "time_created",
        sortable: true
    },
    {
        title: "Last Modified",
        key: "time_modified",
        sortable: true
    },
    {
        title: "Standard",
        key: "standard_id"
    }
])

const { data, isLoading } = useQuery({
    queryKey: ['projectsDetails', currentPage, currentItemsPerPage],
    queryFn: async () => {
        const response = await ProjectService.getProjects({ page: currentPage.value, limit: currentItemsPerPage.value })
        return response.data
    },
    refetchOnWindowFocus: true,
    keepPreviousData: true,
    staleTime: 30000
})

const projects: Ref<ProjectInterface[]> = computed(() => (data.value?.projects || []).map((project) => {
    return {
        ...project,
        time_created: millisecondsToTime(project.time_created),
        time_modified: millisecondsToTime(project.time_modified),
        standard_id: project.standard_id.name
    }
}))
const count = computed(() => data.value?.count || 0)

const updateOptions = ({ page, itemsPerPage }) => {
    currentPage.value = page
    currentItemsPerPage.value = itemsPerPage
}

</script>

<template>
    <v-sheet class="d-flex flex-column">
        <v-sheet fluid class="fill-height d-flex flex-column pa-2 bg-white dark:bg-[#18222e]"
            style="flex-shrink: 0; overflow-y: auto; border-left: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0;">
            <v-sheet fluid class="fill-width d-flex flex-column pa-2 bg-white dark:bg-[#18222e]"
                style="flex-shrink: 0;">
                <new-project-form />
            </v-sheet>
            <v-sheet>
                <v-data-table-server v-model:items-per-page="currentItemsPerPage" :items="projects"
                    :items-length="count" :headers="headers" item-value="id" :loading="isLoading"
                    @update:options="updateOptions">
                </v-data-table-server>
            </v-sheet>
        </v-sheet>
    </v-sheet>
</template>