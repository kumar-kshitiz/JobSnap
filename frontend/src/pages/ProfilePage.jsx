import React, { useState } from 'react';
import PersonalInfo from './Profile/PersonalInfo';
import Education from './Profile/Education';
import WorkExperience from './Profile/WorkExperience';
import Other from './Profile/Other';
import CustomFields from './Profile/CustomFields';
import '../styles/css/index2.css';
import '../styles/css/styles.css';

const ProfilePage = () => {
  const [activeTab, setActiveTab] = useState('personal');
  // Central state to hold data from all sections
  const [profileData, setProfileData] = useState({
    personal: {},
    education: {},   // Could store arrays inside here, e.g. { educations: [] }
    work: {},        // Same idea for experiences
    other: {},
    custom: {}
  });

  // API call to save the combined profile
  const saveProfile = async (data) => {
    try {
      const response = await fetch('http://localhost:5000/api/profile', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      const result = await response.json();
      if (response.ok) {
        alert("Profile saved successfully!");
        console.log(result.message);
      } else {
        alert(`Failed to save profile: ${result.error || 'Unknown error'}`);
      }
    } catch (error) {
      console.error('Error saving profile:', error);
      alert("Failed to save profile. Check console for details.");
    }
  };

  // Validate everything before saving
  const handleGlobalSave = () => {
    const { personal, education, work, other, custom } = profileData;
    //
    // 1) Personal Info Checks
    //
    if (!personal.firstName || !personal.lastName) {
      alert("Please enter your first and last name in Personal Info.");
      return;
    }
    if (!personal.email) {
      alert("Please enter your email in Personal Info.");
      return;
    }
    if (!personal.phone) {
      alert("Please enter your phone number in Personal Info.");
      return;
    }

    //
    // 2) Education Checks (if you're storing an array of educations)
    //
    // For example, if you have something like: profileData.education = { educations: [...] }
    if (education.educations && education.educations.length > 0) {
      for (let i = 0; i < education.educations.length; i++) {
        const edu = education.educations[i];
        if (!edu.school) {
          alert(`Education #${i + 1}: School name is required.`);
          return;
        }
        if (!edu.degree) {
          alert(`Education #${i + 1}: Degree is required.`);
          return;
        }
      }
    }
    // else if you require at least one education record:
    // else {
    //   alert("Please add at least one education record.");
    //   return;
    // }

    //
    // 3) Work Experience Checks (if storing an array of experiences)
    //
    // Example: profileData.work = { experiences: [...] }
    if (work.experiences && work.experiences.length > 0) {
      for (let i = 0; i < work.experiences.length; i++) {
        const exp = work.experiences[i];
        if (!exp.company) {
          alert(`Work Experience #${i + 1}: Company is required.`);
          return;
        }
        if (!exp.position) {
          alert(`Work Experience #${i + 1}: Position is required.`);
          return;
        }
      }
    }
    // else {
    //   alert("Please add at least one work experience record.");
    //   return;
    // }

    //
    // 4) Other Info Checks
    //
    if (!other.expectedSalary) {
      alert("Please enter your expected salary in Other Info.");
      return;
    }
    if (!other.coverLetter) {
      alert("Please enter a cover letter in Other Info.");
      return;
    }
    // If you want to require a resume file:
    // if (!other.resumeFile) {
    //   alert("Please upload your resume in Other Info.");
    //   return;
    // }

    //
    // 5) Custom Fields (optional)
    //
    // If you store custom fields as an array in custom.fields, you could do:
    // if (custom.fields && custom.fields.length > 0) {
    //   for (let i = 0; i < custom.fields.length; i++) {
    //     const field = custom.fields[i];
    //     if (!field.label) {
    //       alert(`Custom Field #${i + 1}: Label is required.`);
    //       return;
    //     }
    //   }
    // }

    //
    // If all checks pass, proceed to save
    //
    saveProfile(profileData);
  };

  const renderTabContent = () => {
    switch (activeTab) {
      case 'personal':
        return (
          <PersonalInfo 
            profileData={profileData.personal} 
            setProfileData={(data) => setProfileData(prev => ({ ...prev, personal: data }))} 
          />
        );
      case 'education':
        return (
          <Education 
            profileData={profileData.education} 
            setProfileData={(data) => setProfileData(prev => ({ ...prev, education: data }))} 
          />
        );
      case 'work':
        return (
          <WorkExperience 
            profileData={profileData.work} 
            setProfileData={(data) => setProfileData(prev => ({ ...prev, work: data }))} 
          />
        );
      case 'other':
        return (
          <Other 
            profileData={profileData.other} 
            setProfileData={(data) => setProfileData(prev => ({ ...prev, other: data }))} 
          />
        );
      case 'custom':
        return (
          <CustomFields 
            profileData={profileData.custom} 
            setProfileData={(data) => setProfileData(prev => ({ ...prev, custom: data }))} 
          />
        );
      default:
        return <PersonalInfo profileData={profileData.personal} setProfileData={(data) => setProfileData(prev => ({ ...prev, personal: data }))} />;
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>JobFill <span className="version">(v1.5.12)</span></h1>
      </header>

      <div className="tabs">
        {['personal', 'education', 'work', 'other', 'custom'].map((tab) => (
          <button 
            key={tab}
            className={`tab ${activeTab === tab ? 'active' : ''}`}
            onClick={() => setActiveTab(tab)}
          >
            {tab.charAt(0).toUpperCase() + tab.slice(1)}
          </button>
        ))}
      </div>

      <div className="form-container">
        {renderTabContent()}
      </div>

      {/* Single Save Button with Validation */}
      <button onClick={handleGlobalSave} className="save-profile-button">
        Save Profile
      </button>
    </div>
  );
};

export default ProfilePage;
