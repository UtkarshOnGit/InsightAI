export default function SessionsList({ sessions, loadChats, selectedSession }) {
  if (!sessions || sessions.length === 0) {
    return <p className="text-gray-500 text-center mt-6 text-sm">No chat sessions found.</p>;
  }

  return (
    <ul className="space-y-2">
      {sessions.map((s) => {
        const isActive = s.session_id === selectedSession;
        return (
          <li
            key={s.session_id}
            onClick={() => loadChats(s.session_id)}
            className={`p-3 rounded-xl cursor-pointer transition-all duration-200 border ${
              isActive 
                ? "bg-blue-50 border-blue-200 shadow-sm" 
                : "bg-white border-transparent hover:bg-gray-50 hover:border-gray-200"
            }`}
          >
            <div className="flex items-center justify-between">
              <span className={`font-mono text-xs ${isActive ? "text-blue-700 font-bold" : "text-gray-600"}`}>
                ID: {s.session_id.slice(0, 8)}...
              </span>
              <span className="text-[10px] uppercase tracking-wider font-semibold text-gray-400">
                View
              </span>
            </div>
          </li>
        );
      })}
    </ul>
  );
}