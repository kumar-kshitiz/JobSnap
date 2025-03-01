// frontend/src/Profile/PersonalInfo.jsx
import React from 'react';
import PropTypes from 'prop-types'; 
import '../../styles/css/index2.css';
import '../../styles/css/styles.css';

function PersonalInfo({ profileData, setProfileData }) {
  const handleChange = (e) => {
    const { id, value } = e.target;
    setProfileData({
      ...profileData,
      [id]: value
    });
  };

  return (
    <div>
      <div className="form-row">
        <div className="form-group">
          <label htmlFor="prefix">Prefix</label>
          <select 
            id="prefix"
            value={profileData.prefix || ''}
            onChange={handleChange}
          >
            <option value="">Select</option>
            <option value="Mr">Mr</option>
            <option value="Mrs">Mrs</option>
            <option value="Ms">Ms</option>
            <option value="Dr">Dr</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="firstName">First Name</label>
          <input
            type="text"
            id="firstName"
            value={profileData.firstName || ''}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="middleName">Middle Name</label>
          <input
            type="text"
            id="middleName"
            value={profileData.middleName || ''}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="lastName">Last Name</label>
          <input
            type="text"
            id="lastName"
            value={profileData.lastName || ''}
            onChange={handleChange}
            required
          />
        </div>
      </div>

      {/* Example: Address Fields */}
      <div className="form-group">
        <label htmlFor="address">Address</label>
        <input 
          type="text" 
          id="address"
          value={profileData.address || ''}
          onChange={handleChange}
        />
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="city">City</label>
          <input
            type="text"
            id="city"
            value={profileData.city || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="state">State</label>
          <input
            type="text"
            id="state"
            value={profileData.state || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="postalCode">Postal Code</label>
          <input
            type="text"
            id="postalCode"
            value={profileData.postalCode || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="country">Country</label>
          <select
            id="country"
            value={profileData.country || ''}
            onChange={handleChange}
          >
            <option value="">Select a country</option>
            <option>United States</option>
            <option>Canada</option>
            <option>United Kingdom</option>
            <option>Australia</option>
            <option>Germany</option>
            <option>France</option>
            <option>Japan</option>
          </select>
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="email">Email</label>
          <input
            type="email"
            id="email"
            value={profileData.email || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="phone">Phone</label>
          <input
            type="tel"
            id="phone"
            value={profileData.phone || ''}
            onChange={handleChange}
          />
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="linkedin">LinkedIn URL</label>
          <input
            type="url"
            id="linkedin"
            value={profileData.linkedin || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="github">Github URL</label>
          <input
            type="url"
            id="github"
            value={profileData.github || ''}
            onChange={handleChange}
          />
        </div>
      </div>
    </div>
  );
}

PersonalInfo.propTypes = {
  profileData: PropTypes.shape({
    prefix: PropTypes.string,
    firstName: PropTypes.string,
    middleName: PropTypes.string,
    lastName: PropTypes.string,
    address: PropTypes.string,
    city: PropTypes.string,
    state: PropTypes.string,
    postalCode: PropTypes.string,
    country: PropTypes.string,
    email: PropTypes.string,
    phone: PropTypes.string,
    linkedin: PropTypes.string,
    github: PropTypes.string
  }).isRequired,
  setProfileData: PropTypes.func.isRequired
};

export default PersonalInfo;
