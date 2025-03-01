import React, { useState } from 'react';
import All_features from '../pages/All_features.jsx';
import { motion, AnimatePresence } from 'framer-motion';
import "../styles/css/navbar.css";
import { useNavigate } from "react-router-dom";


const Navbar = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [showFeatures, setShowFeatures] = useState(false);

  const toggleMenu = () => setIsMenuOpen(!isMenuOpen);
  const toggleFeatures = () => setShowFeatures(!showFeatures);

  const navigate = useNavigate();

  return (
    <nav className="navbar navbar-expand-lg navbar-light bg-light fixed-top">
      <div className="img d-flex align-items-center">
        <img src="./images/logo.png" alt="JobSnap" className="img-fluid" style={{ height: '50px', width: 'auto', marginRight: '10px', borderRadius: '8px' }} />
      </div>
      <button 
        className="navbar-toggler" 
        type="button" 
        onClick={toggleMenu}
        aria-controls="navbarNavDropdown" 
        aria-expanded={isMenuOpen} 
        aria-label="Toggle navigation"
      >
        <span className="navbar-toggler-icon"></span>
      </button>

      <div className={`collapse navbar-collapse ${isMenuOpen ? 'show' : ''}`} id="navbarNavDropdown">
        <ul className="navbar-nav">
          
          <li className="nav-item dropdown">
            <button 
              className="nav-link btn btn-link dropdown-toggle" 
              onClick={toggleFeatures}
            >
              Features
            </button>
          </li>
          <div className='Authentication'>
            <button className='login' onClick={() => navigate("/login")}>Login</button>
            <button className='signup' onClick={() => navigate("/signup")}>Signup</button>
          </div>
        </ul>
      </div>

      <AnimatePresence>
        {showFeatures && (
          <motion.div 
            initial={{ opacity: 0, y: -20 }} 
            animate={{ opacity: 1, y: 0 }} 
            exit={{ opacity: 0, y: -20 }} 
            transition={{ duration: 0.3 }}
            className="position-absolute bg-white shadow p-3" 
            style={{ top: '60px', left: '0', width: '100%', zIndex: 1000 }}
          >
            <All_features />
          </motion.div>
        )}
      </AnimatePresence>
    </nav>
  );
};

export default Navbar;