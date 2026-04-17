import api from '@services/api'

class ExerciseService {
  sendMessage = async(data:any) => {
    try {
      const response = await api.post(`/exercise/interactive/`, data)
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  createGapAnalysis = async (data:any) => {
    try {
      const response = await api.post(`/gap-analysis/`, data)
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  getTaskStatus = async (params:any) => {
    try {
      const response = await api.get(`/tasks/status/`, {params})
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }
  
  createExercise = async (data: any) => {
    try {
      const response = await api.post(`/exercise/`, data)
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  createAfterActionReport = async(data:any) => {
    try {
      const response = await api.post(`/exercise/report/`, data)
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }

  getAfterActionReport = async(params:any) => {
    try {
      const response = await api.get(`/exercise/report/`, {params})
      return Promise.resolve(response)
    } catch (error: any) {
      return Promise.reject(error.response)
    }
  }
}

export default new ExerciseService()