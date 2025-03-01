// frontend/src/Profile/Education.jsx
import React from 'react';
import PropTypes from 'prop-types';
import '../../styles/css/index2.css';
import '../../styles/css/styles.css';

function Education({ profileData, setProfileData }) {
  // If not defined, default to empty array
  const educations = profileData.educations || [];

  const handleFieldChange = (index, field, value) => {
    const updated = [...educations];
    updated[index][field] = value;
    setProfileData({ educations: updated });
  };

  const addEducation = () => {
    const newEdu = {
      id: Date.now(),
      school: '',
      degree: '',
      major: '',
      startDate: '',
      endDate: ''
    };
    setProfileData({ educations: [...educations, newEdu] });
  };

  const removeEducation = (id) => {
    setProfileData({ educations: educations.filter(e => e.id !== id) });
  };

  return (
    <div>
      {educations.map((edu, index) => (
        <div key={edu.id} style={{ marginBottom: '16px' }}>
          <div className="form-group">
            <label>School or Institution</label>
            <div style={{ display: 'flex' }}>
              <input 
                type="text"
                value={edu.school}
                onChange={(e) => handleFieldChange(index, 'school', e.target.value)}
                required
              />
              {educations.length > 1 && (
                <button
                  type="button"
                  className="remove-link"
                  onClick={() => removeEducation(edu.id)}
                  style={{ marginLeft: '8px' }}
                >
                  [-] Remove
                </button>
              )}
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Degree</label>
              <select
                value={edu.degree}
                onChange={(e) => handleFieldChange(index, 'degree', e.target.value)}
                required
              >
                <option value="">Select a degree</option>
                <option>High School Diploma</option>
                <option>Associate Degree</option>
                <option>Bachelor of Science</option>
                <option>Bachelor of Arts</option>
                <option>Master of Science</option>
                <option>Master of Arts</option>
                <option>PhD</option>
                <option>Other</option>
              </select>
            </div>
            <div className="form-group">
              <label>Major</label>
              <input
                type="text"
                value={edu.major}
                onChange={(e) => handleFieldChange(index, 'major', e.target.value)}
                required
              />
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Start Date</label>
              <input
                type="date"
                value={edu.startDate}
                onChange={(e) => handleFieldChange(index, 'startDate', e.target.value)}
                required
              />
            </div>
            <div className="form-group">
              <label>End Date</label>
              <input
                type="date"
                value={edu.endDate}
                onChange={(e) => handleFieldChange(index, 'endDate', e.target.value)}
              />
            </div>
          </div>
        </div>
      ))}

      <button type="button" className="add-more" onClick={addEducation}>
        [+] Add Education
      </button>
    </div>
  );
}

Education.propTypes = {
  profileData: PropTypes.shape({
    educations: PropTypes.arrayOf(
      PropTypes.shape({
        id: PropTypes.number,
        school: PropTypes.string,
        degree: PropTypes.string,
        major: PropTypes.string,
        startDate: PropTypes.string,
        endDate: PropTypes.string
      })
    )
  }).isRequired,
  setProfileData: PropTypes.func.isRequired
};

export default Education;
