import { Link } from 'react-router-dom'

const Register = () => {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center px-4">
      <div className="w-full max-w-md bg-white rounded-2xl shadow-md p-8 text-center">
        <h1 className="text-2xl font-bold text-gray-900 mb-2">Create an account</h1>
        <p className="text-sm text-gray-500 mb-8">Choose your role to get started</p>

        <div className="flex flex-col gap-4">
          <Link
            to="/register/student"
            className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition text-center"
          >
            Register as Student
          </Link>
          <Link
            to="/register/teacher"
            className="w-full bg-white hover:bg-gray-50 text-indigo-600 font-semibold py-3 rounded-xl border-2 border-indigo-600 transition text-center"
          >
            Register as Teacher
          </Link>
        </div>

        <p className="text-center text-sm text-gray-500 mt-8">
          Already have an account?{' '}
          <Link to="/login" className="text-indigo-600 font-medium hover:underline">
            Sign in
          </Link>
        </p>
      </div>
    </div>
  )
}

export default Register
