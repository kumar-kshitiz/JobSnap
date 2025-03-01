// frontend/src/Profile/Other.jsx
import React from 'react';
import PropTypes from 'prop-types';
import '../../styles/css/index2.css';
import '../../styles/css/styles.css';

function Other({ profileData, setProfileData }) {
  const handleChange = (e) => {
    const { id, value } = e.target;
    setProfileData({
      ...profileData,
      [id]: value
    });
  };

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    setProfileData({
      ...profileData,
      resumeFile: file
    });
  };

  return (
    <div>
      <div className="form-row">
        <div className="form-group">
          <label htmlFor="currentSalary">Current Salary</label>
          <input 
            type="number" 
            id="currentSalary" 
            min="0"
            value={profileData.currentSalary || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="expectedSalary">Expected Salary</label>
          <input 
            type="number" 
            id="expectedSalary" 
            min="0"
            value={profileData.expectedSalary || ''}
            onChange={handleChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="noticePeriod">Notice Period</label>
          <input 
            type="text" 
            id="noticePeriod"
            value={profileData.noticePeriod || ''}
            onChange={handleChange}
          />
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="coverLetter">Cover Letter</label>
        <textarea 
          id="coverLetter" 
          rows={8}
          value={profileData.coverLetter || ''}
          onChange={handleChange}
        />
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="genderIdentity">Gender Identity</label>
          <select 
            id="genderIdentity"
            value={profileData.genderIdentity || 'Prefer not to say'}
            onChange={handleChange}
          >
            <option>Prefer not to say</option>
            <option>Male</option>
            <option>Female</option>
            <option>Non-binary</option>
            <option>Other</option>
          </select>
        </div>
        <div className="form-group">
          <label htmlFor="ethnicity">Race / Ethnicity</label>
          <select 
            id="ethnicity"
            value={profileData.ethnicity || 'Prefer not to say'}
            onChange={handleChange}
          >
            <option>Prefer not to say</option>
            <option>Asian</option>
            <option>Black or African American</option>
            <option>Hispanic or Latino</option>
            <option>White</option>
            <option>Other</option>
          </select>
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="veteran">Veteran Status</label>
        <select 
          id="veteran"
          value={profileData.veteran || 'Prefer not to say'}
          onChange={handleChange}
        >
          <option>Prefer not to say</option>
          <option>I am a veteran</option>
          <option>I am not a veteran</option>
          <option>Protected veteran</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="resumeFile">Resume / CV (less than 2MB)</label>
        <input 
          type="file" 
          id="resumeFile" 
          accept=".pdf,.doc,.docx" 
          onChange={handleFileChange}
        />
      </div>
    </div>
  );
}

Other.propTypes = {
  profileData: PropTypes.shape({
    currentSalary: PropTypes.oneOfType([PropTypes.string, PropTypes.number]),
    expectedSalary: PropTypes.oneOfType([PropTypes.string, PropTypes.number]),
    noticePeriod: PropTypes.string,
    coverLetter: PropTypes.string,
    genderIdentity: PropTypes.string,
    ethnicity: PropTypes.string,
    veteran: PropTypes.string,
    resumeFile: PropTypes.any
  }).isRequired,
  setProfileData: PropTypes.func.isRequired
};

export default Other;
