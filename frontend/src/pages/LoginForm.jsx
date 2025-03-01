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
        alert(data.message); // "Login successful"

        // Redirect to "/home" after successful login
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
          <h1 className="h3 mb-3">Get started</h1>
          <Link to="/signup" className="h5" style={{ textDecoration: "none" }}>
            Sign Up?
          </Link>
        </div>

        <form className="custom-form2" onSubmit={handleSubmit}>
          <div className="mb-3">
            <label htmlFor="exampleInputEmail1" className="form-label">
              Email address
            </label>
            <input
              type="email"
              className="form-control"
              id="exampleInputEmail1"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="mb-3">
            <label htmlFor="exampleInputPassword1" className="form-label">
              Password
            </label>
            <div className="input-group custom-input2">
              <input
                type={passwordVisible ? "text" : "password"}
                className="form-control"
                id="exampleInputPassword1"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
              <button
                className="btn btn-outline-secondary input-group-text"
                type="button"
                onClick={togglePasswordVisibility}
              >
                <i className={`bi ${passwordVisible ? "bi-eye-slash" : "bi-eye"}`}></i>
              </button>
            </div>
          </div>
          <div className="d-flex justify-content-between mb-3">
            <div className="form-check custom-input">
              <input
                type="checkbox"
                className="form-check-input"
                id="exampleCheck1"
              />
              <label className="form-check-label" htmlFor="exampleCheck1">
                Remember me
              </label>
            </div>
            <div>
              <a href="#" className="custom-forget-password">
                Forget your password?
              </a>
            </div>
          </div>
          <button type="submit" className="btn btn-primary w-100 custom-verify">
            Sign-in
          </button>
        </form>
      </div>
    </div>
  );
};

export default LoginForm;