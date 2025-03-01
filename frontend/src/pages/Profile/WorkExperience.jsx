// frontend/src/Profile/WorkExperience.jsx
import React from 'react';
import PropTypes from 'prop-types';
import '../../styles/css/index2.css';
import '../../styles/css/styles.css';

function WorkExperience({ profileData, setProfileData }) {
  const experiences = profileData.experiences || [];

  const handleFieldChange = (index, field, value) => {
    const updated = [...experiences];
    updated[index][field] = value;
    setProfileData({ experiences: updated });
  };

  const addExperience = () => {
    const newExp = {
      id: Date.now(),
      company: '',
      position: '',
      location: '',
      startDate: '',
      endDate: '',
      description: ''
    };
    setProfileData({ experiences: [...experiences, newExp] });
  };

  const removeExperience = (id) => {
    setProfileData({ experiences: experiences.filter(exp => exp.id !== id) });
  };

  return (
    <div>
      {experiences.map((exp, index) => (
        <div key={exp.id} style={{ marginBottom: '16px' }}>
          <div className="form-group">
            <label>Company</label>
            <div style={{ display: 'flex' }}>
              <input 
                type="text"
                value={exp.company}
                onChange={(e) => handleFieldChange(index, 'company', e.target.value)}
                required
              />
              {experiences.length > 1 && (
                <button 
                  type="button"
                  className="remove-link"
                  onClick={() => removeExperience(exp.id)}
                  style={{ marginLeft: '8px' }}
                >
                  [-] Remove
                </button>
              )}
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Position</label>
              <input
                type="text"
                value={exp.position}
                onChange={(e) => handleFieldChange(index, 'position', e.target.value)}
                required
              />
            </div>
            <div className="form-group">
              <label>Location</label>
              <input
                type="text"
                value={exp.location}
                onChange={(e) => handleFieldChange(index, 'location', e.target.value)}
                required
              />
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Start Date</label>
              <input
                type="date"
                value={exp.startDate}
                onChange={(e) => handleFieldChange(index, 'startDate', e.target.value)}
                required
              />
            </div>
            <div className="form-group">
              <label>End Date</label>
              <input
                type="date"
                value={exp.endDate}
                onChange={(e) => handleFieldChange(index, 'endDate', e.target.value)}
              />
            </div>
          </div>

          <div className="form-group">
            <label>Description</label>
            <textarea
              rows={4}
              value={exp.description}
              onChange={(e) => handleFieldChange(index, 'description', e.target.value)}
              required
            />
          </div>
        </div>
      ))}

      <button type="button" className="add-more" onClick={addExperience}>
        [+] Add Experience
      </button>
    </div>
  );
}

WorkExperience.propTypes = {
  profileData: PropTypes.shape({
    experiences: PropTypes.arrayOf(
      PropTypes.shape({
        id: PropTypes.number,
        company: PropTypes.string,
        position: PropTypes.string,
        location: PropTypes.string,
        startDate: PropTypes.string,
        endDate: PropTypes.string,
        description: PropTypes.string
      })
    )
  }).isRequired,
  setProfileData: PropTypes.func.isRequired
};

export default WorkExperience;
