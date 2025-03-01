// frontend/src/Profile/CustomFields.jsx
import React from 'react';
import PropTypes from 'prop-types';
import '../../styles/css/index2.css';
import '../../styles/css/styles.css';

function CustomFields({ profileData, setProfileData }) {
  const fields = profileData.fields || [];

  const handleFieldChange = (id, key, value) => {
    const updated = fields.map((field) => {
      if (field.id === id) {
        return { ...field, [key]: value };
      }
      return field;
    });
    setProfileData({ fields: updated });
  };

  const addField = () => {
    const newField = {
      id: Date.now(),
      label: '',
      type: 'text',
      required: false
    };
    setProfileData({ fields: [...fields, newField] });
  };

  const removeField = (id) => {
    setProfileData({ fields: fields.filter(field => field.id !== id) });
  };

  return (
    <div>
      {fields.map((field) => (
        <div key={field.id} className="form-row">
          <div className="form-group">
            <label>Field Label</label>
            <input
              type="text"
              value={field.label}
              onChange={(e) => handleFieldChange(field.id, 'label', e.target.value)}
              required
            />
          </div>
          <div className="form-group">
            <label>Field Type</label>
            <select
              value={field.type}
              onChange={(e) => handleFieldChange(field.id, 'type', e.target.value)}
              required
            >
              <option value="text">Text</option>
              <option value="number">Number</option>
              <option value="date">Date</option>
              <option value="email">Email</option>
              <option value="tel">Phone</option>
              <option value="url">URL</option>
              <option value="textarea">Text Area</option>
            </select>
          </div>
          <div className="form-group">
            <label>Required</label>
            <select
              value={field.required ? 'true' : 'false'}
              onChange={(e) => handleFieldChange(field.id, 'required', e.target.value === 'true')}
            >
              <option value="false">No</option>
              <option value="true">Yes</option>
            </select>
          </div>
          {fields.length > 1 && (
            <div className="form-group">
              <button
                type="button"
                className="remove-link"
                onClick={() => removeField(field.id)}
              >
                [-] Remove
              </button>
            </div>
          )}
        </div>
      ))}

      <button type="button" className="add-more" onClick={addField}>
        [+] Add Custom Field
      </button>
    </div>
  );
}

CustomFields.propTypes = {
  profileData: PropTypes.shape({
    fields: PropTypes.arrayOf(
      PropTypes.shape({
        id: PropTypes.number,
        label: PropTypes.string,
        type: PropTypes.string,
        required: PropTypes.bool
      })
    )
  }).isRequired,
  setProfileData: PropTypes.func.isRequired
};

export default CustomFields;
