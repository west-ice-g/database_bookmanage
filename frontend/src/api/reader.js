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

export function register(data) {
  return api.post('/readers/register', data)
}

export function readerLogin(data) {
  return api.post('/readers/login', data)
}

export function getMyInfo() {
  return api.get('/readers/me')
}

export function getMyBorrows(params) {
  return api.get('/readers/me/borrows', { params })
}

export function updateMyProfile(data) {
  return api.put('/readers/me', data)
}

export function changeMyPassword(data) {
  return api.put('/readers/me/password', data)
}

export function uploadReaderAvatar(file) {
  const formData = new FormData()
  formData.append('file', file)
  return api.put('/readers/me/avatar', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}
