import { ref } from 'vue'
import type { Ref } from 'vue'
import { defineStore } from 'pinia'
import {ProjectInterface} from "@utils/types"

export const useProjectStore = defineStore('projectsDetails', () => {
  const projects:Ref<ProjectInterface[]> = ref([])
  
  function saveProjects(projectDetails: ProjectInterface[]) {
    projects.value = [...projectDetails]
  }

  return { projects, saveProjects }
})
