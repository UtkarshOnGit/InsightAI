export default function Navbar({ onLogout }) {
  return (
    <nav className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-10">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          
          <div className="flex items-center">
            <div className="flex-shrink-0 flex items-center gap-2">
              <span className="text-2xl">⚡️</span>
              <h1 className="text-xl font-bold text-gray-900 tracking-tight">
                Insight<span className="text-blue-600">AI</span>
              </h1>
            </div>
          </div>

          <div className="flex items-center space-x-4">
            <span className="text-sm text-gray-500 font-medium">Workspace Admin</span>
            <button
              onClick={onLogout}
              className="bg-red-50 hover:bg-red-100 text-red-600 px-4 py-2 rounded-lg text-sm font-semibold transition-colors duration-200"
            >
              Log Out
            </button>
          </div>

        </div>
      </div>
    </nav>
  );
}