import { useState } from "react";
import { login } from "../services/api";

export default function Login({ setToken, goToSignup }) {

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = async () => {
    console.log("CLICKED LOGIN 🚀");
    try {
      setError("");

      const data = await login(email, password);
      console.log("API RESPONSE:", data);
      if (!data.token) {
        throw new Error("Invalid credentials");
      }

      setToken(data.token);
      localStorage.setItem("token", data.token);
      localStorage.setItem("api_key", data.api_key);

    } catch (err) {
      console.error(err);
      setError("Login failed. Check your credentials.");
    }
  };

  return (
    <div className="flex items-center justify-center h-screen bg-gray-100">

      <div className="bg-white p-8 rounded-xl shadow-md w-80">

        <h2 className="text-2xl font-bold mb-4 text-center">
          InsightAI Login
        </h2>

        {/* Error message */}
        {error && (
          <p className="text-red-500 text-sm mb-3 text-center">
            {error}
          </p>
        )}

        <input
          className="w-full p-2 border mb-3 rounded focus:outline-none focus:ring-2 focus:ring-blue-400"
          placeholder="Email"
          onChange={(e) => setEmail(e.target.value)}
        />

        <input
          type="password"
          className="w-full p-2 border mb-3 rounded focus:outline-none focus:ring-2 focus:ring-blue-400"
          placeholder="Password"
          onChange={(e) => setPassword(e.target.value)}
        />

        <button
          onClick={handleLogin}
          className="w-full bg-blue-500 hover:bg-blue-600 text-white p-2 rounded transition"
        >
          Login
        </button>

        {/* Signup redirect */}
        <p className="text-sm mt-4 text-center">
          Don’t have an account?{" "}
          <span
            className="text-blue-500 cursor-pointer hover:underline"
            onClick={goToSignup}
          >
            Sign up
          </span>
        </p>

      </div>

    </div>
  );
}