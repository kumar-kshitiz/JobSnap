# backend/app.py
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import subprocess

from bson import ObjectId
import pandas as pd
from ai import process_pdfs
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from filter_jobs import filter_jobs_xlsx  # <-- We now import filter_jobs_xlsx

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from frontend

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# -------------------------
# MongoDB Setup
# -------------------------
client = MongoClient("mongodb://localhost:27017/")
db = client['jobsnap']
profiles_collection = db['profiles']
users_collection = db['users']

# -------------------------
# 1) AI Resume Upload/Processing Endpoints
# -------------------------
scripts = {
    "Job": "filter_jobs.py",
    "Automate": "Excel_extract.py",
    "Profile": "profile_script.py",
    "Track": "track_script.py"
}

@app.route('/run/<feature>', methods=['GET'])
def run_script(feature):
    if feature in scripts:
        try:
            # Run the respective script
            subprocess.run(["python", scripts[feature]], check=True)
            return jsonify({"message": f"{feature} script ran successfully!"}), 200
        except subprocess.CalledProcessError as e:
            return jsonify({"error": f"Failed to run {feature} script", "details": str(e)}), 500
    else:
        return jsonify({"error": "Invalid feature name"}), 400
    
@app.route('/api/upload', methods=['POST'])
def upload_files():
    """
    Expects 'job_desc' and 'resume' files in multipart/form-data.
    Uses process_pdfs() from ai.py to generate an updated resume.
    """
    if 'job_desc' not in request.files or 'resume' not in request.files:
        return jsonify({"error": "Both job description and resume PDFs are required"}), 400

    job_desc = request.files['job_desc']
    resume = request.files['resume']

    job_desc_path = os.path.join(UPLOAD_FOLDER, "job_description.pdf")
    resume_path = os.path.join(UPLOAD_FOLDER, "resume.pdf")
    output_pdf = os.path.join(OUTPUT_FOLDER, "updated_resume.pdf")

    job_desc.save(job_desc_path)
    resume.save(resume_path)

    # Process the PDFs using your AI function
    process_pdfs(job_desc_path, resume_path, output_pdf)

    return jsonify({"message": "Resume processed successfully!", "download_url": "/api/download"}), 200

@app.route('/api/download', methods=['GET'])
def download_file():
    """Return the updated resume PDF as a download."""
    output_pdf = os.path.join(OUTPUT_FOLDER, "updated_resume.pdf")
    return send_file(output_pdf, as_attachment=True)

@app.route('/api/data', methods=['GET'])
def get_data():
    """Simple test endpoint to verify backend is working."""
    return jsonify({"message": "API is working!"})

# -------------------------
# 2) Profile Management Endpoints
# -------------------------
@app.route('/api/profile', methods=['POST'])
def save_profile():
    """
    Expects JSON in the request body with:
    {
      "personal": {...},
      "education": {...},
      "work": {...},
      "other": {...},
      "custom": {...}
    }
    """
    profile_data = request.get_json()
    if not profile_data:
        return jsonify({"error": "No profile data provided"}), 400

    # Insert into MongoDB
    profiles_collection.insert_one(profile_data)
    return jsonify({"message": "Profile saved successfully"}), 201

@app.route('/api/profile', methods=['GET'])
def get_profile():
    """Fetches a single profile (for demo, returns the first found)."""
    profile = profiles_collection.find_one()
    if profile:
        profile['_id'] = str(profile['_id'])  # Convert ObjectId to string
        return jsonify(profile), 200
    return jsonify({"error": "Profile not found"}), 404

# -------------------------
# 3) Job Listings (Placeholder)
# -------------------------
@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    """
    Placeholder for job scraping logic or aggregator.
    Return a list of dummy jobs.
    """
    jobs = [
        {"title": "Software Developer", "company": "Tech Corp", "location": "New York", "salary": "$100k-$120k"},
        {"title": "Data Scientist", "company": "Data Inc", "location": "San Francisco", "salary": "$110k-$130k"}
    ]
    return jsonify({"jobs": jobs}), 200

# -------------------------
# 4) User Authentication Endpoints
# -------------------------
@app.route('/api/register', methods=['POST'])
def register_user():
    """
    Expects JSON: { "name": "...", "email": "...", "password": "..." }
    Creates a new user in the 'users' collection.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    # Check if user already exists
    existing_user = users_collection.find_one({"email": email})
    if existing_user:
        return jsonify({"error": "User already exists"}), 400

    # Hash the password
    hashed_pw = generate_password_hash(password)
    users_collection.insert_one({
        "name": name,
        "email": email,
        "password": hashed_pw
    })
    return jsonify({"message": "User registered successfully"}), 201

@app.route('/api/login', methods=['POST'])
def login_user():
    """
    Expects JSON: { "email": "...", "password": "..." }
    Checks user credentials.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = users_collection.find_one({"email": email})
    if not user:
        return jsonify({"error": "User not found"}), 404

    if not check_password_hash(user["password"], password):
        return jsonify({"error": "Incorrect password"}), 401

    return jsonify({"message": "Login successful"}), 200

@app.route('/api/forgot-password', methods=['POST'])
def forgot_password():
    """
    Expects JSON: { "email": "..." }
    Placeholder route. In production, you'd send a reset email or token.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    email = data.get('email')
    if not email:
        return jsonify({"error": "Email is required"}), 400

    user = users_collection.find_one({"email": email})
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Placeholder for real email-based password reset
    return jsonify({"message": "Password reset link sent (placeholder)"}), 200

# -------------------------
# 5) Filter Jobs (JSON Response)
# -------------------------
@app.route('/filter-timesjobs', methods=['GET'])
def filter_timesjobs():
    """
    Example usage:
    GET /filter-timesjobs?profile_id=64fabc123...
    Returns a JSON list of filtered jobs from jobs.xlsx
    """
    profile_id = request.args.get('profile_id')
    if not profile_id:
        return jsonify({"error": "Missing profile_id"}), 400

    try:
        filtered_df = filter_jobs_xlsx(profile_id)
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

    # Convert DataFrame to JSON
    jobs_list = filtered_df.to_dict(orient="records")
    return jsonify({"jobs": jobs_list}), 200

# -------------------------
# 6) Filter Jobs and Return as Excel
# -------------------------
@app.route('/filter-timesjobs-excel', methods=['GET'])
def filter_timesjobs_excel():
    """
    GET /filter-timesjobs-excel?profile_id=...
    Filters the same jobs.xlsx but returns an Excel file (filtered_jobs.xlsx).
    """
    profile_id = request.args.get('profile_id')
    if not profile_id:
        return jsonify({"error": "Missing profile_id"}), 400

    try:
        # filter_jobs_xlsx returns a DataFrame
        filtered_df = filter_jobs_xlsx(profile_id)
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

    # Save filtered DataFrame to an Excel file
    output_file = "filtered_jobs.xlsx"
    filtered_df.to_excel(output_file, index=False)

    # Check if file was created
    if not os.path.exists(output_file):
        return jsonify({"error": "Failed to create filtered_jobs.xlsx"}), 500

    # Return as download
    return send_file(output_file, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
