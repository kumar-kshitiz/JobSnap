import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../styles/css/form.css";

function SignUpForm() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (password !== confirmPassword) {
      alert("Passwords do not match!");
      return;
    }

    try {
      const response = await fetch("http://127.0.0.1:5000/api/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, password }),
      });
      const data = await response.json();
      if (response.ok) {
        alert("Sign-up successful!");
        navigate("/login");
      } else {
        alert(data.error || "Sign-up failed");
      }
    } catch (error) {
      console.error("Sign-up error:", error);
      alert("An error occurred. Check console.");
    }
  };

  return (
    <div className="d-flex justify-content-center align-items-center custom-form">
      <div className="container p-4" style={{ minWidth: "500px" }}>
        <div className="text-center mb-3">
          <img
            src="./images/logo.png"
            alt="Logo"
            className="img-fluid"
            style={{ maxWidth: "250px" }}
          />
        </div>
        <div className="mb-6 text-center">
          <h1 className="h3 mb-3">Create an Account</h1>
        </div>
        <form className="custom-form2" onSubmit={handleSubmit}>
          <div className="mb-3">
            <label htmlFor="name" className="form-label">
              Full Name
            </label>
            <input
              type="text"
              className="form-control"
              id="name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          </div>
          <div className="mb-3">
            <label htmlFor="signupEmail" className="form-label">
              Email address
            </label>
            <input
              type="email"
              className="form-control"
              id="signupEmail"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="mb-3">
            <label htmlFor="signupPassword" className="form-label">
              Password
            </label>
            <input
              type="password"
              className="form-control"
              id="signupPassword"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>
          <div className="mb-3">
            <label htmlFor="confirmPassword" className="form-label">
              Confirm Password
            </label>
            <input
              type="password"
              className="form-control"
              id="confirmPassword"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              required
            />
          </div>
          <button type="submit" className="btn btn-primary w-100 custom-verify">
            Sign Up
          </button>
        </form>
      </div>
    </div>
  );
}

export default SignUpForm;
