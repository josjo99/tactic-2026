// services/fileService.js
import api from '@services/api'

class FileService {
  uploadFile = async (formData: FormData) => {
    try {
      console.log("7", formData)
      const response = await api.post('/files/', formData)
      return Promise.resolve(response)
    } catch (error) {   
      console.error('File upload error:', error)
      const errorMessage = error.response?.data?.message || 'Failed to upload file'
      throw new Error(errorMessage)
    }
  }

  getFiles = async (params:any) => {
    try {
      const response = await api.get('/files/', {params})
      return Promise.resolve(response)
    } catch (error) {
      console.error('Failed to fetch files:', error)
      throw error
    }
  }

  deleteFile = async (fileId) => {
    try {
      const response = await api.delete(`/route/TODO/${fileId}`)
      return Promise.resolve(response)
    } catch (error) {
      console.error('Failed to delete file:', error)
      throw error
    }
  }

  getFileContent = async(params:any) => {
    try {
      const response = await api.get('/files/', {params})
      return Promise.resolve(response)
    } catch (error) {
      console.error('Failed to fetch file contents:', error)
      throw error
    }
  }

  updateFileContent = async(params, content: string) => {
    try {
      const formData = new FormData()
      formData.append('content', content)
      const response = await api.put('/files/', formData, { params })
      return Promise.resolve(response)
    } catch (error) {
      console.error('Failed to fetch file contents:', error)
      throw error
    }
  }
}

export default new FileService()
