import api from './index'

export function login(data) {
  return api.post('/admin/login', data)
}

export function getOverview() {
  return api.get('/statistics/overview')
}
