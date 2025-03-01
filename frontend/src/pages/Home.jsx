import React from "react";
import { useNavigate } from "react-router-dom";
import "../styles/css/index.css";
import Navbar from "../layouts/Navbar.jsx";

const Home = ({ apiData }) => {
  const navigate = useNavigate(); // Hook for navigation

  // Define the mapping of items to routes
  const routes = {
    Job: "/job",
    AI: "/ai",
    Profile: "/profile",
    Track: "/track",
  };

  return (
    <div className="container">
      <Navbar />
      {/* Feature Buttons */}
      <div className="grid-container">
        {["Job", "AI", "Profile", "Track"].map((item) => (
          <div key={item} className="grid-item" onClick={() => navigate(routes[item])} style={{ cursor: "pointer" }}>
            {item}
          </div>
        ))}
      </div>

      {/* Display API Data from Flask */}
      <div className="api-data">
        <h3>Flask API Response:</h3>
        <p>{apiData ? apiData : "Loading data from Flask..."}</p>
      </div>
    </div>
  );
};

export default Home;

