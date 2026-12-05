import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { getStudentMe, getTeacherMe } from '../services/api'

const Dashboard = () => {
  const navigate = useNavigate()
  const user = JSON.parse(localStorage.getItem('user') || 'null')

  const [profile, setProfile] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    if (!user) {
      navigate('/login')
      return
    }

    const fetchProfile = async () => {
      try {
        const res =
          user.role === 'student' ? await getStudentMe() : await getTeacherMe()
        const data = await res.json()
        if (res.ok) setProfile(data)
        else setError('Failed to load profile.')
      } catch {
        setError('Network error.')
      } finally {
        setLoading(false)
      }
    }

    if (user.role === 'student' || user.role === 'teacher') {
      fetchProfile()
    } else {
      setLoading(false)
    }
  }, []) // eslint-disable-line react-hooks/exhaustive-deps

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin" />
      </div>
    )
  }

  return (
    <div className="max-w-4xl mx-auto px-4 py-10">
      {/* Welcome banner */}
      <div className="bg-indigo-600 text-white rounded-2xl px-8 py-6 mb-8">
        <p className="text-indigo-200 text-sm mb-1">Welcome back,</p>
        <h1 className="text-3xl font-bold">
          {user.first_name} {user.last_name}
        </h1>
        <span className="inline-block mt-2 text-xs bg-indigo-500 px-3 py-1 rounded-full capitalize">
          {user.role}
        </span>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-400 text-red-700 rounded-lg px-4 py-3 text-sm mb-6">
          {error}
        </div>
      )}

      {profile && (
        <div className="bg-white rounded-2xl shadow-md p-8">
          <h2 className="text-lg font-semibold text-gray-800 mb-4">Profile Details</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <ProfileRow label="Email" value={profile.user?.email} />
            <ProfileRow label="Phone" value={profile.phone || '—'} />

            {user.role === 'student' && (
              <>
                <ProfileRow label="Date of Birth" value={profile.date_of_birth || '—'} />
                <ProfileRow label="Enrolled" value={profile.enrollment_date} />
                <ProfileRow label="Address" value={profile.address || '—'} />
              </>
            )}

            {user.role === 'teacher' && (
              <>
                <ProfileRow label="Subject" value={profile.subject || '—'} />
                <ProfileRow label="Hire Date" value={profile.hire_date} />
                <ProfileRow label="Bio" value={profile.bio || '—'} />
              </>
            )}
          </div>
        </div>
      )}
    </div>
  )
}

const ProfileRow = ({ label, value }) => (
  <div className="bg-gray-50 rounded-lg px-4 py-3">
    <p className="text-xs text-gray-500 mb-0.5">{label}</p>
    <p className="text-sm font-medium text-gray-800">{value}</p>
  </div>
)

export default Dashboard
