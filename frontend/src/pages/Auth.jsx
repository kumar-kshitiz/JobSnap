import React from "react";
// import "../styles/css/index.css";
import "../styles/css/homerhome.css";
import Navbar from "../layouts/Navbar.jsx";
import { useNavigate } from "react-router-dom";


const Home = () => {
  const navigate = useNavigate(); 

  return (
    <div className="container">
      <Navbar/>
      
      <div class="background">
      <span></span>
      <span></span>
      <span></span>
      <span></span>
      <span></span>
      </div>

      <h1>Welcome to Job Scraper</h1>
      <div className="loginsignupbuttons">
        <button className='btn login' onClick={() => navigate("/login")}>Login</button>
        <button className='btn signup' onClick={() => navigate("/signup")}>Signup</button>
      </div>
      

    </div>
  );
};

export default Home;
