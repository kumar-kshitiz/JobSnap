import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import "../styles/css/form.css";

const LoginForm = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [passwordVisible, setPasswordVisible] = useState(false);

  const navigate = useNavigate();

  const togglePasswordVisibility = () => {
    setPasswordVisible(!passwordVisible);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await fetch("http://127.0.0.1:5000/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (response.ok) {
        alert(data.message); 
        navigate("/home");   
      } else {
        alert(data.error || "Login failed");
      }
    } catch (error) {
      console.error("Login error:", error);
      alert("An error occurred. Check console.");
    }
  };

  return (
    <div className="form-container">
      <div className="form-box">
        <div className="logo-container">
          <img src="./images/logo.png" alt="Logo" className="logo" />
        </div>
        <h1 className="form-title">Get started</h1>
        <Link to="/signup" className="signup-link">Sign Up?</Link>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Email address</label>
            <input
              type="email"
              className="form-input"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="form-group">
            <label>Password</label>
            <div className="password-wrapper">
              <input
                type={passwordVisible ? "text" : "password"}
                className="form-input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
              <button type="button" className="password-toggle" onClick={togglePasswordVisibility}>
                {passwordVisible ? "🙈" : "👁️"}
              </button>
            </div>
          </div>

          <div className="form-options">
            <label>
              <input type="checkbox" /> Remember me
            </label>
            <Link to="#" className="forgot-password">Forgot your password?</Link>
          </div>

          <button type="submit" className="form-button">Sign-in</button>
        </form>
      </div>
    </div>
  );
};

export default LoginForm;
