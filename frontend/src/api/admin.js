import api from './index'

export function login(data) {
  return api.post('/admin/login', data)
}

export function getOverview() {
  return api.get('/statistics/overview')
}

export function changeAdminPassword(data) {
  return api.put('/admin/me/password', data)
}

export function uploadAdminAvatar(file) {
  const formData = new FormData()
  formData.append('file', file)
  return api.put('/admin/me/avatar', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}
