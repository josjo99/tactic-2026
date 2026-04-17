<script setup lang="ts">
import { useMutation } from '@tanstack/vue-query'
import { watch, ref, provide } from 'vue'
import ProjectService from '@services/projectService'
import router from '@/router'
import ExerciseConfigurationModal from './ExerciseConfigurationModal.vue'

const projectName = ref('')
const isFormSubmitted = ref(false)
const isExerciseModalVisible = ref(false)
const projectId = ref('')

const { mutate } = useMutation({
    mutationFn: async (project_name: string) => {
        const response = await ProjectService.createProject(project_name)
        return response.data
    },
    onSuccess: (data) => {
        isExerciseModalVisible.value = true
        projectId.value = data.project.id
    },
    onError: (err) => {
        console.log(err)
        // Trigger notification
    }
})

watch(isFormSubmitted, () => {
    if (isFormSubmitted.value && projectName.value !== '') {
        mutate(projectName.value)
    }
    isFormSubmitted.value = false
})

const handleFormSubmit = () => {
    isFormSubmitted.value = true
}

provide('project_id',projectId)

</script>
<template>
    <div class="ma-2">
        <v-form v-on:submit.prevent="handleFormSubmit">
            <v-row>
                <v-col cols="12" md="4" sm="6">
                    <v-text-field label="Name" v-model="projectName" required></v-text-field>
                </v-col>
                <v-col cols="12" md="4" sm="6">
                    <v-btn type="submit" size="x-large">Create Project</v-btn>
                    <exercise-configuration-modal v-model:visible="isExerciseModalVisible" />
                </v-col>
            </v-row>
        </v-form>
    </div>
</template>