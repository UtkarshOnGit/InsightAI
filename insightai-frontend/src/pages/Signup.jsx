import { useState } from "react";
import { signup } from "../services/api";

export default function Signup({ setToken, goToLogin }) {
  const [companyName, setCompanyName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState(""); // New state for feedback

  const handleSignup = async () => {
    try {
      setError("");
      const data = await signup(companyName, email, password);
      
      // Store token and update App state
      setToken(data.token); 
      localStorage.setItem("token", data.token);
      localStorage.setItem("api_key", data.api_key);
      localStorage.setItem("account_status", data.account_status);
      
    } catch (err) {
      // This now catches the "Email already used" error from api.js
      setError(err.message);
    }
  };

  return (
    <div className="flex items-center justify-center h-screen bg-gray-100">
      <div className="bg-white p-8 rounded-xl shadow-md w-80">
        <h2 className="text-2xl font-bold mb-4">Create Account</h2>

        {error && <p className="text-red-500 text-sm mb-3 text-center">{error}</p>}

        <input
          className="w-full p-2 border mb-3 rounded"
          placeholder="Company Name"
          onChange={(e) => setCompanyName(e.target.value)}
        />
        <input
          className="w-full p-2 border mb-3 rounded"
          placeholder="Email"
          onChange={(e) => setEmail(e.target.value)}
        />
        <input
          type="password"
          className="w-full p-2 border mb-3 rounded"
          placeholder="Password"
          onChange={(e) => setPassword(e.target.value)}
        />

        <button
          onClick={handleSignup}
          className="w-full bg-green-500 hover:bg-green-600 text-white p-2 rounded transition"
        >
          Sign Up
        </button>

        <p className="text-sm mt-4 text-center">
          Already have an account?{" "}
          <span
            className="text-blue-500 cursor-pointer hover:underline"
            onClick={goToLogin}
          >
            Login
          </span>
        </p>
      </div>
    </div>
  );
}