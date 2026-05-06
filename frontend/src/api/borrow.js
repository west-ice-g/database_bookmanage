import api from './index'

export function getBorrows(params) {
  return api.get('/borrows', { params })
}

export function borrowBook(data) {
  return api.post('/borrows', data)
}

export function returnBook(id) {
  return api.put(`/borrows/${id}/return`)
}
