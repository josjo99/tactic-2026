import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useProjectDetailStore = defineStore('projectDetail', () => {
  const id = ref('')
  const conversation_id = ref('')
  const name = ref('')
  const files = ref([])
  const isNewProject = ref(false)
  const activeFile = ref({
    name: "",
    id: "",
  })
  const activeTask = ref({})
  
  function setProjectId(project_id?: string) {
    if (project_id) {
      id.value = project_id
    }
  }

  function setConversationId(conversation?: string) {
    if (conversation) {
      conversation_id.value = conversation
    }
  }

  function setProjectName(project_name?: string) {
    if (project_name) {
      name.value = project_name
    }
  }

  function setProjectFiles(projectFiles?: any) {
    if (projectFiles) {
      files.value = projectFiles
    }
  }

  function setIsNewProject(new_project?: boolean) {
    if (new_project !== undefined) {
      isNewProject.value = new_project
    }
  }

  function setActiveFile(file){
    if(file.name !== "" && file.id !== "") {
      activeFile.value.name = file.name
      activeFile.value.id = file.id
    }
  }

  function setActiveTask(task){
    if(task !== null ){
      activeTask.value = task
    } 
  }

  return { 
    id, 
    conversation_id, 
    name, 
    files, 
    isNewProject,
    activeFile,
    activeTask, 
    setProjectId,
    setConversationId,
    setProjectName,
    setProjectFiles,
    setIsNewProject,
    setActiveFile,
    setActiveTask
  }
})