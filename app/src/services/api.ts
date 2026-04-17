import axios from 'axios';
import type {AxiosRequestConfig} from 'axios'

class API {
  axios_instance: any;
  
  constructor() {
    this.axios_instance = axios.create(
      {
        baseURL: import.meta.env.VITE_APP_API_BASE_URL,
        timeout: 60000,
      }
    )
  }

  async get(url: string, config?: AxiosRequestConfig) {
    return this.axios_instance.get(url, config)
  }

  async post(url: string, data: any, config?: AxiosRequestConfig) {
    return this.axios_instance.post(url, data, config)
  }

  async put(url: string, data: any, config?: AxiosRequestConfig) {
    return this.axios_instance.put(url, data, config)
  }

  async delete(url: string) {
    return this.axios_instance.delete(url)
  }
}

export default new API()
