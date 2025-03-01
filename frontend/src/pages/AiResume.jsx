import React, { useState } from "react";
import Navbar from "../layouts/Navbar.jsx";

const AiResume = () => {
  const [jobDesc, setJobDesc] = useState(null);
  const [resume, setResume] = useState(null);
  const [message, setMessage] = useState("");
  const [downloadUrl, setDownloadUrl] = useState("");

  const handleFileChange = (e, type) => {
    if (type === "job_desc") setJobDesc(e.target.files[0]);
    else if (type === "resume") setResume(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!jobDesc || !resume) {
      setMessage("Please upload both PDFs.");
      return;
    }

    const formData = new FormData();
    formData.append("job_desc", jobDesc);
    formData.append("resume", resume);

    try {
      const response = await fetch("http://127.0.0.1:5000/api/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      if (response.ok) {
        setMessage("Upload successful! You can download the updated resume.");
        setDownloadUrl("http://127.0.0.1:5000" + data.download_url);
      } else {
        setMessage(data.error || "Something went wrong!");
      }
    } catch (error) {
      setMessage("Error connecting to backend.");
    }
  };

  return (
    
    <div className="container mt-5">
      <div className="card p-4 shadow-lg">
        <h2 className="text-center">Upload Job Description & Resume</h2>
        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Job Description (PDF)</label>
            <input type="file" className="form-control" accept="application/pdf" onChange={(e) => handleFileChange(e, "job_desc")} />
          </div>
          <div className="mb-3">
            <label className="form-label">Resume (PDF)</label>
            <input type="file" className="form-control" accept="application/pdf" onChange={(e) => handleFileChange(e, "resume")} />
          </div>
          <button type="submit" className="btn btn-primary w-100">Upload & Process</button>
        </form>

        {message && <div className="alert alert-info mt-3">{message}</div>}

        {downloadUrl && (
          <div className="text-center mt-3">
            <a href={downloadUrl} className="btn btn-success" download>Download Updated Resume</a>
          </div>
        )}
      </div>
    </div>
  );
};

export default AiResume;