import api from '@services/api'

class ProjectService {
  getProjects = async (params:any) => {
    try {
      const response = await api.get(`projects/`, {params})
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  getProjectDetails = async (params:any) => {
    try {
      const response = await api.get(`projects/`, { params })
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  createProject = async (project_name: string) => {
    try {
      const response = await api.post(`projects/`, { name: project_name })
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }
}

export default new ProjectService()
