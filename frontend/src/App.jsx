// frontend/src/App.jsx
import React, { useState, useEffect } from "react";
import ReactDOM from "react-dom/client";
import axios from "axios";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Home from "./pages/Auth";         // or a placeholder
import Auth from "./pages/Auth";         // or a placeholder
import JobPage from "./pages/Jobpage";   // if you created a job scraping UI
import ProfilePage from "./pages/ProfilePage";
import TrackPage from "./pages/TrackPage";
import AiResume from "./pages/AiResume"; 
import LoginForm from "./pages/LoginForm";
import SignUpForm from "./pages/SignUpForm";


function App() {
  const [apiData, setApiData] = useState("");

  // Simple test call to verify "API is working!"
  useEffect(() => {
    axios
      .get("http://127.0.0.1:5000/api/data")
      .then((response) => setApiData(response.data.message))
      .catch((error) => console.error("Error fetching data:", error));
  }, []);

  return (
    <BrowserRouter>
    
      <Routes>
        <Route path="/" element={<Auth />} />
        <Route path="/home" element={<Home apiData={apiData} />} />
        <Route path="/job" element={<JobPage />} />
        <Route path="/profile" element={<ProfilePage />} />
        <Route path="/track" element={<TrackPage />} />
        <Route path="/ai-resume" element={<AiResume />} />
        <Route path="/login" element={<LoginForm />} />
        <Route path="/signup" element={<SignUpForm />} />
      </Routes>
    </BrowserRouter>
  );
}

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(<App />);

export default App;
