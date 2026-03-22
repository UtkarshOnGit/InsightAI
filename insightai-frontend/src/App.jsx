import { useState, useEffect } from "react";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Dashboard from "./pages/Dashboard";

function App() {
  // Initialize token from localStorage so the user stays logged in on refresh
  const [token, setToken] = useState(localStorage.getItem("token"));
  
  // State to toggle between Login and Signup forms
  const [isLoginView, setIsLoginView] = useState(true);

  // Logout function to clear state and storage
  const handleLogout = () => {
    localStorage.removeItem("token");
    setToken(null);
  };

  // --- THE LOGIC GATE ---
  // If a token is present, we render the Dashboard. 
  // We pass the handleLogout function so a button in the Dashboard can trigger it.
  if (token) {
    return <Dashboard token={token} onLogout={handleLogout} />;
  }

  // If no token, we show the Auth screens
  return (
    <div className="min-h-screen bg-gray-100">
      {isLoginView ? (
        <Login 
          setToken={setToken} 
          goToSignup={() => setIsLoginView(false)} 
        />
      ) : (
        <Signup 
          setToken={setToken} 
          goToLogin={() => setIsLoginView(true)} 
        />
      )}
    </div>
  );
}

export default App;