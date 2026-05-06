import api from './index'

export function getReaders(params) {
  return api.get('/readers', { params })
}

export function getReader(id) {
  return api.get(`/readers/${id}`)
}

export function createReader(data) {
  return api.post('/readers', data)
}

export function updateReader(id, data) {
  return api.put(`/readers/${id}`, data)
}

export function deleteReader(id) {
  return api.delete(`/readers/${id}`)
}
