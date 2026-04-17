<script setup lang="ts">
import { ref, reactive, computed, inject } from 'vue'
import { useRouter } from 'vue-router'
import { useMutation } from '@tanstack/vue-query'
import FileService from '@/services/fileService'
import type { ExerciseData } from "@interfaces/exerciseData"

interface Props {
  visible?: boolean;
}

const props = withDefaults(defineProps<Props>(), {
  visible: false
})

const emit = defineEmits(['update:visible'])

const formRef = ref(null)
const valid = ref(false)
const router = useRouter()
const id = inject('project_id')

const dialog = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const exerciseData: ExerciseData = reactive({
  background: null as File | File,
  systems: null as File | File,
  irp: null as File | File,
  bcdr: null as File | File,
  attackType: "",
  standard: "NIS2"
})

const { mutate } = useMutation({
  mutationFn: async (data: ExerciseData) => {
    const response = await FileService.uploadFile(data)
    return response.data
  },
  onSuccess: (data) => {
    emit('update:visible', false)
    router.push({path: `/projects/${id.value}`})
  },
  onError: (err) => {
    console.log(err)
    resetForm()
    // Trigger notification
  }
})

const resetForm = () => {
  Object.assign(exerciseData, {
    background: null as File | File,
    systems: null as File | File,
    irp: null as File | File,
    bcdr: null as File | File,
  })
  formRef.value?.reset()
  dialog.value = false
}

const handleSave = async () => {
  const submitData = new FormData()
  submitData.append('background', exerciseData.background)
  submitData.append('irp', exerciseData.irp)
  submitData.append('systems', exerciseData.systems)
  submitData.append('bcdr', exerciseData.bcdr)
  submitData.append('attack_type', exerciseData.attackType)
  submitData.append('standard', exerciseData.standard)
  submitData.append('project_id',id.value)
  mutate(submitData)
}

</script>

<template>
  <v-dialog v-model="dialog" max-width="600" persistent>
    <v-card title="Exercise Configuration">
      <v-card-text>
        <v-form ref="formRef" v-model="valid" v-on:submit.prevent="">
          <v-row dense>
            <v-col cols="12" md="4" sm="6">
              <v-select :items="['NIS2']" label="Standard" v-model="exerciseData.standard" required
                auto-first-selected></v-select>
            </v-col>
            <v-col cols="12" md="4" sm="6">
              <v-file-input label="Background" v-model="exerciseData.background" required></v-file-input>
            </v-col>
            <v-col cols="12" md="4" sm="6">
              <v-file-input label="BCDR" v-model="exerciseData.bcdr" required></v-file-input>
            </v-col>
            <v-col cols="12" md="4" sm="6">
              <v-file-input label="Incident Response Plan" v-model="exerciseData.irp" required></v-file-input>
            </v-col>
            <v-col cols="12" md="4" sm="6">
              <v-file-input label="Systems" v-model="exerciseData.systems" required></v-file-input>
            </v-col>
            <v-col cols="12" md="4" sm="6">
              <v-select :items="['Ransomware', 'Deepfake']" label="Attack Type" v-model="exerciseData.attackType"
                required></v-select>
            </v-col>
          </v-row>
        </v-form>
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn color="primary" text="Save" variant="tonal" @click="handleSave"></v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>