const BASE_URL = '/api'

// ---------------------------------------------------------------------------
// Token helpers
// ---------------------------------------------------------------------------

export const getAccessToken = () => localStorage.getItem('access')
export const getRefreshToken = () => localStorage.getItem('refresh')

export const saveTokens = (access, refresh) => {
  localStorage.setItem('access', access)
  localStorage.setItem('refresh', refresh)
}

export const clearTokens = () => {
  localStorage.removeItem('access')
  localStorage.removeItem('refresh')
}

// ---------------------------------------------------------------------------
// Base fetch wrapper — auto-attaches Bearer token
// ---------------------------------------------------------------------------

const request = async (endpoint, options = {}) => {
  const token = getAccessToken()
  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...options.headers,
  }

  const response = await fetch(`${BASE_URL}${endpoint}`, {
    ...options,
    headers,
  })

  // Try to refresh if 401
  if (response.status === 401) {
    const refreshed = await refreshAccessToken()
    if (refreshed) {
      const retryHeaders = {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${getAccessToken()}`,
        ...options.headers,
      }
      const retry = await fetch(`${BASE_URL}${endpoint}`, {
        ...options,
        headers: retryHeaders,
      })
      return retry
    }
  }

  return response
}

// ---------------------------------------------------------------------------
// Refresh access token silently
// ---------------------------------------------------------------------------

const refreshAccessToken = async () => {
  const refresh = getRefreshToken()
  if (!refresh) return false

  try {
    const res = await fetch(`${BASE_URL}/auth/token/refresh/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh }),
    })

    if (res.ok) {
      const data = await res.json()
      localStorage.setItem('access', data.access)
      return true
    }
    clearTokens()
    return false
  } catch {
    clearTokens()
    return false
  }
}

// ---------------------------------------------------------------------------
// Auth endpoints
// ---------------------------------------------------------------------------

export const loginUser = async (email, password) => {
  const res = await fetch(`${BASE_URL}/auth/login/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  })
  return res
}

export const registerStudent = async (data) => {
  const res = await fetch(`${BASE_URL}/auth/register/student/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
  return res
}

export const registerTeacher = async (data) => {
  const res = await fetch(`${BASE_URL}/auth/register/teacher/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
  return res
}

export const logoutUser = async () => {
  const refresh = getRefreshToken()
  const res = await request('/auth/logout/', {
    method: 'POST',
    body: JSON.stringify({ refresh }),
  })
  return res
}

// ---------------------------------------------------------------------------
// Student endpoints
// ---------------------------------------------------------------------------

export const getStudents = () => request('/students/')
export const getStudentMe = () => request('/students/me/')
export const updateStudentMe = (data) =>
  request('/students/me/', { method: 'PATCH', body: JSON.stringify(data) })

// ---------------------------------------------------------------------------
// Teacher endpoints
// ---------------------------------------------------------------------------

export const getTeachers = () => request('/teachers/')
export const getTeacherMe = () => request('/teachers/me/')
export const updateTeacherMe = (data) =>
  request('/teachers/me/', { method: 'PATCH', body: JSON.stringify(data) })
