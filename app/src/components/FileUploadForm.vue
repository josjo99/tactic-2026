<template>
    <v-form ref="form" @submit.prevent="$emit('submit')">
        <v-row>
            <!-- File Upload -->
            <v-col cols="12">
                <v-file-input v-model="internalFile" label="Select PDF File *" accept=".pdf"
                    prepend-icon="mdi-file-pdf-box" show-size :rules="fileRules" :disabled="isUploading"
                    @update:model-value="handleFileChange" clearable>
                    <template #selection="{ fileNames }">
                        <v-chip v-for="fileName in fileNames" :key="fileName" color="primary" label size="small">
                            {{ fileName }}
                        </v-chip>
                    </template>
                </v-file-input>

                <!-- File Info Display -->
                <v-alert v-if="fileInfo" type="info" variant="tonal" density="compact" class="mt-2">
                    <div class="text-caption">
                        <div><strong>Name:</strong> {{ fileInfo.name }}</div>
                        <div><strong>Type:</strong> {{ fileInfo.type }}</div>
                    </div>
                </v-alert>
            </v-col>

            <!-- Tags Input -->
            <v-col cols="12">
                <v-combobox v-model="internalTags" label="Tags *" multiple chips clearable :rules="tagsRules"
                    :disabled="isUploading" hint="Press Enter to add a tag" persistent-hint>
                    <template #chip="{ props, item }">
                        <v-chip v-bind="props" closable color="primary" variant="elevated">
                            {{ item.title }}
                        </v-chip>
                    </template>
                </v-combobox>
            </v-col>

            <!-- Upload Requirements Info -->
            <v-col cols="12">
                <v-alert type="warning" variant="tonal" density="compact">
                    <div class="text-caption">
                        <strong>Requirements:</strong>
                        <ul class="ml-4 mt-1">
                            <li>Only PDF files are accepted</li>
                            <li>At least one tag is required</li>
                        </ul>
                    </div>
                </v-alert>
            </v-col>
        </v-row>
    </v-form>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
    file: {
        type: [File, null],
        default: null
    },
    tags: {
        type: Array,
        default: () => []
    },
    isUploading: {
        type: Boolean,
        default: false
    }
})

const emit = defineEmits(['update:file', 'update:tags', 'submit'])

const form = ref(null)
const internalFile = ref(props.file)
const internalTags = ref([...props.tags])

// File info for display
const fileInfo = computed(() => {
    if (!internalFile.value || Array.isArray(internalFile.value) && internalFile.value.length === 0) {
        return null
    }

    const file = Array.isArray(internalFile.value) ? internalFile.value[0] : internalFile.value

    return {
        name: file.name,
        type: file.type || 'application/pdf'
    }
})

// Watch for changes and emit
watch(internalFile, (newValue) => {
    const file = Array.isArray(newValue) ? (newValue[0] || null) : newValue
    emit('update:file', file)
})

watch(internalTags, (newValue) => {
    emit('update:tags', newValue || [])
}, { deep: true })

const handleFileChange = (file) => {
    internalFile.value = file
}

// Expose methods to parent
const validate = async () => {
    return await form.value.validate()
}

const reset = () => {
    form.value.reset()
    internalFile.value = null
    internalTags.value = []
}

defineExpose({
    validate,
    reset
})
</script>
