import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { registerStudent } from '../services/api'
import InputField from '../components/InputField'
import Alert from '../components/Alert'

const RegisterStudent = () => {
  const navigate = useNavigate()

  const [form, setForm] = useState({
    first_name: '',
    last_name: '',
    email: '',
    password: '',
    confirm_password: '',
    phone: '',
    date_of_birth: '',
    address: '',
  })
  const [errors, setErrors] = useState({})
  const [apiError, setApiError] = useState('')
  const [loading, setLoading] = useState(false)

  const validate = () => {
    const errs = {}
    if (!form.first_name.trim()) errs.first_name = 'First name is required.'
    if (!form.last_name.trim()) errs.last_name = 'Last name is required.'
    if (!form.email) errs.email = 'Email is required.'
    if (!form.password) errs.password = 'Password is required.'
    else if (form.password.length < 8) errs.password = 'Min 8 characters.'
    if (form.password !== form.confirm_password)
      errs.confirm_password = 'Passwords do not match.'
    return errs
  }

  const handleChange = (e) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }))
    setErrors((prev) => ({ ...prev, [e.target.name]: '' }))
    setApiError('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    const errs = validate()
    if (Object.keys(errs).length) return setErrors(errs)

    setLoading(true)
    try {
      // Strip empty optional fields so Django doesn't receive "" for date/text
      const payload = Object.fromEntries(
        Object.entries(form).filter(([, v]) => v !== '')
      )
      const res = await registerStudent(payload)
      const data = await res.json()

      if (!res.ok) {
        const msg = Object.values(data).flat()[0] || 'Registration failed.'
        setApiError(typeof msg === 'string' ? msg : JSON.stringify(msg))
        return
      }

      // Save auth data directly to localStorage
      localStorage.setItem('access', data.access)
      localStorage.setItem('refresh', data.refresh)
      localStorage.setItem('user', JSON.stringify(data.user))

      navigate('/dashboard')
    } catch {
      setApiError('Network error. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center px-4 py-10">
      <div className="w-full max-w-lg bg-white rounded-2xl shadow-md p-8">
        <h1 className="text-2xl font-bold text-gray-900 mb-1">Student Registration</h1>
        <p className="text-sm text-gray-500 mb-6">Create your student account</p>

        <Alert type="error" message={apiError} />

        <form onSubmit={handleSubmit} className="mt-4 flex flex-col gap-4" noValidate>
          <div className="grid grid-cols-2 gap-4">
            <InputField
              label="First Name"
              id="first_name"
              name="first_name"
              type="text"
              placeholder="John"
              value={form.first_name}
              onChange={handleChange}
              error={errors.first_name}
            />
            <InputField
              label="Last Name"
              id="last_name"
              name="last_name"
              type="text"
              placeholder="Doe"
              value={form.last_name}
              onChange={handleChange}
              error={errors.last_name}
            />
          </div>

          <InputField
            label="Email"
            id="email"
            name="email"
            type="email"
            placeholder="you@example.com"
            value={form.email}
            onChange={handleChange}
            error={errors.email}
            autoComplete="email"
          />

          <div className="grid grid-cols-2 gap-4">
            <InputField
              label="Password"
              id="password"
              name="password"
              type="password"
              placeholder="Min 8 characters"
              value={form.password}
              onChange={handleChange}
              error={errors.password}
            />
            <InputField
              label="Confirm Password"
              id="confirm_password"
              name="confirm_password"
              type="password"
              placeholder="Repeat password"
              value={form.confirm_password}
              onChange={handleChange}
              error={errors.confirm_password}
            />
          </div>

          <InputField
            label="Phone (optional)"
            id="phone"
            name="phone"
            type="tel"
            placeholder="+1 234 567 890"
            value={form.phone}
            onChange={handleChange}
          />

          <InputField
            label="Date of Birth (optional)"
            id="date_of_birth"
            name="date_of_birth"
            type="date"
            value={form.date_of_birth}
            onChange={handleChange}
          />

          <div className="flex flex-col gap-1">
            <label htmlFor="address" className="text-sm font-medium text-gray-700">
              Address (optional)
            </label>
            <textarea
              id="address"
              name="address"
              rows={2}
              placeholder="123 Main St, City"
              value={form.address}
              onChange={handleChange}
              className="w-full rounded-lg border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 resize-none"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-2.5 rounded-lg transition disabled:opacity-60 disabled:cursor-not-allowed mt-2"
          >
            {loading ? 'Creating account…' : 'Create Student Account'}
          </button>
        </form>

        <p className="text-center text-sm text-gray-500 mt-6">
          Already have an account?{' '}
          <Link to="/login" className="text-indigo-600 font-medium hover:underline">
            Sign in
          </Link>{' '}
          ·{' '}
          <Link to="/register" className="text-indigo-600 font-medium hover:underline">
            Back
          </Link>
        </p>
      </div>
    </div>
  )
}

export default RegisterStudent
