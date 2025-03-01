import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../styles/css/index.css";
import Navbar from "../layouts/Navbar.jsx";

const Home = () => {
  const navigate = useNavigate();
  const [message, setMessage] = useState(""); // State to store feedback

 

  // Function to call the Flask API and run the respective Python script
  const handleClick = async (item) => {
    try {
      const response = await fetch(`http://127.0.0.1:5000/run/${item}`);
      const data = await response.json();
      if (response.ok) {
        setMessage(data.message); // Show success message
      } else {
        setMessage(`Error: ${data.error}`); // Show error message
      }
    } catch (error) {
      setMessage("Failed to connect to server");
    }
  };

  return (
    <div className="container">
      <Navbar />
      {/* Feature Buttons */}
      <div className="grid-container">
        {["Job", "AI", "Profile", "Track"].map((item) => (
          <div
            key={item}
            className="grid-item"
            onClick={() => handleClick(item)}
            style={{ cursor: "pointer" }}
          >
            {item}
          </div>
        ))}
      </div>

      {/* Display API Response Message */}
      {message && <div className="feedback">{message}</div>}
    </div>
  );
};

export default Home;
