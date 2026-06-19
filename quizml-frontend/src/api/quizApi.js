import axios from 'axios'

// Produksi pakai URL Railway, development pakai proxy Vite
const BASE_URL = import.meta.env.VITE_API_URL || '/api'

const api = axios.create({
  baseURL: BASE_URL,
  headers: { 'Content-Type': 'application/json' },
  timeout: 15000,
})

// Auth
export const register   = (payload) => api.post('/auth/register', payload)
export const login      = (payload) => api.post('/auth/login', payload)
export const getProfile = (nim)     => api.get(`/auth/profile/${nim}`)
export const getHistory = (nim)     => api.get(`/auth/history/${nim}`)

// Quiz
export const getQuestions = (level) => {
  const params = level ? { level } : {}
  return api.get('/quiz/questions', { params })
}
export const submitQuiz = (payload) => api.post('/quiz/submit', payload)

export default api
