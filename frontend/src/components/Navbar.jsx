import { useState, useEffect } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { logoutUser } from '../services/api'

const Navbar = () => {
  const navigate = useNavigate()
  // Read user from localStorage on each render via state
  const [user, setUser] = useState(() =>
    JSON.parse(localStorage.getItem('user') || 'null')
  )

  // Keep Navbar in sync when other pages write to localStorage
  useEffect(() => {
    const sync = () =>
      setUser(JSON.parse(localStorage.getItem('user') || 'null'))
    window.addEventListener('storage', sync)
    // Also re-check on focus (same-tab navigation)
    window.addEventListener('focus', sync)
    return () => {
      window.removeEventListener('storage', sync)
      window.removeEventListener('focus', sync)
    }
  }, [])

  const handleLogout = async () => {
    await logoutUser()
    localStorage.removeItem('access')
    localStorage.removeItem('refresh')
    localStorage.removeItem('user')
    setUser(null)
    navigate('/login')
  }

  return (
    <nav className="bg-indigo-600 text-white shadow-md">
      <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
        <Link to="/" className="text-xl font-bold tracking-tight">
          StudentApp
        </Link>

        <div className="flex items-center gap-4">
          {user ? (
            <>
              <span className="text-sm text-indigo-200">
                {user.first_name} {user.last_name}
                <span className="ml-2 text-xs bg-indigo-500 px-2 py-0.5 rounded-full capitalize">
                  {user.role}
                </span>
              </span>
              <Link to="/dashboard" className="text-sm hover:text-indigo-200 transition">
                Dashboard
              </Link>
              <button
                onClick={handleLogout}
                className="text-sm bg-white text-indigo-600 px-3 py-1.5 rounded-lg font-medium hover:bg-indigo-50 transition"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="text-sm hover:text-indigo-200 transition">
                Login
              </Link>
              <Link
                to="/register"
                className="text-sm bg-white text-indigo-600 px-3 py-1.5 rounded-lg font-medium hover:bg-indigo-50 transition"
              >
                Register
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}

export default Navbar
