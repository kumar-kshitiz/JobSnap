import os
import fitz  # PyMuPDF
import requests
import json
from textwrap import wrap
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq API details
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"


def extract_text_from_pdf(pdf_path):
    """Extract text from a given PDF file."""
    try:
        if not os.path.exists(pdf_path):
            print(f"❌ Error: File not found - {pdf_path}")
            return ""

        doc = fitz.open(pdf_path)
        text = "\n".join([page.get_text("text") for page in doc])

        if not text.strip():
            print(f"⚠ Warning: Extracted text is empty from {pdf_path}")

        return text.strip()
    
    except Exception as e:
        print(f"❌ Error extracting text from {pdf_path}: {e}")
        return ""


def modify_resume_with_ai(job_desc, resume_text):
    """Send job description and resume text to AI API for enhancement."""
    if not job_desc or not resume_text:
        print("❌ Error: Job description or resume text is empty.")
        return "AI API not responding"

    prompt = f"""
    You are an AI assistant that improves resumes based on job descriptions.
    Don't write any additional lines not related to the resume.

    *Instructions:*
    - Optimize the resume to closely align with the job description.
    - Maintain the original format and structure of the resume.
    - Replace or enhance keywords to match those in the job description.
    - Ensure the resume follows an ATS-friendly format.
    - If any essential section (such as Soft Skills, Hard Skills, Strengths, or Weaknesses) is missing, add it.

    Return the output as a structured JSON list:
    [
        {{"type": "heading", "text": "Work Experience"}},
        {{"type": "normal", "text": "Software Engineer at XYZ Company, 2022-2024"}},
        {{"type": "newsection", "text": "Projects"}}
    ]
    Each entry must have a "type" (`heading`, `normal`, or `newsection`) and a "text" field.
    Do not add extra formatting or explanations.

    *Job Description:*
    {job_desc}

    *Resume:*
    {resume_text}

    Provide the improved resume text:
    """

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}",
    }
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.8,
        "top_p": 0.9
    }
    
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data, timeout=30)
        print(f"🔹 Response Status Code: {response.status_code}")  # Debugging
        
        response.raise_for_status()  # Raise error for HTTP failures

        response_json = response.json()
        response_text = response_json.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

        if not response_text:
            print("❌ Error: AI returned an empty response.")
            return "AI API not responding"
        
        return response_text
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error communicating with AI API: {e}")
        return "AI API not responding"
    except json.JSONDecodeError:
        print("❌ Error: Invalid JSON response from API")
        return "AI API not responding"


import json

import json

def save_to_pdf(text, output_pdf):
    """Save structured JSON text into a PDF with proper formatting, ensuring no overlap."""
    if not text.strip():
        print("❌ Error: No text provided to save in PDF.")
        return

    try:
        structured_data = json.loads(text)  # Parse AI JSON response

        doc = fitz.open()
        page = doc.new_page()
        font_size = 10
        bold_font = "times-bold"
        regular_font = "times-roman"
        page_width = page.rect.width  # Get full page width
        y = 50  # Initial vertical position

        for i, entry in enumerate(structured_data):
            text_type = entry.get("type", "normal")
            text_content = entry.get("text", "").strip()
            if not text_content:
                continue

            if text_type in ["heading", "newsection"]:
                # **Ensure text does not overlap previous content**
                if y + 40 > 750:  # If not enough space for heading, move to a new page
                    page = doc.new_page()
                    y = 50  

                y += 15  # Extra space before the line
                page.draw_line((50, y), (page_width - 50, y))  # Full-width horizontal line
                y += 20  # Extra space after the line

                page.insert_text((50, y), text_content, fontsize=14, fontname=bold_font)
                y += 30  # Move down after heading
            elif text_type == "normal":
                wrapped_text = "\n".join(wrap(text_content, width=80))  # Wrap text properly

                # **If the wrapped text exceeds the line, move it below the line**
                if i > 0 and structured_data[i - 1].get("type") in ["heading", "newsection"]:
                    y += 10  # Add space before normal text to separate it

                page.insert_text((50, y), wrapped_text, fontsize=10, fontname=regular_font)
                y += 15 * (wrapped_text.count("\n") + 1)  # Adjust based on wrapped lines

            if y > 750:  # Handle page overflow properly
                page = doc.new_page()
                y = 50  # Reset y position for new page

        doc.save(output_pdf)
        doc.close()
        print(f"✅ Updated resume saved successfully: {output_pdf}")

    except Exception as e:
        print(f"❌ Error saving PDF: {e}")




def process_pdfs(job_desc_pdf, resume_pdf, output_pdf):
    """Main function to process PDFs and generate an updated resume."""
    print("🔹 Extracting text from job description PDF...")
    job_desc = extract_text_from_pdf(job_desc_pdf)

    print("🔹 Extracting text from resume PDF...")
    resume_text = extract_text_from_pdf(resume_pdf)
    
    if not job_desc:
        print("❌ Error: Job description PDF is empty or could not be extracted.")
        return
    
    if not resume_text:
        print("❌ Error: Resume PDF is empty or could not be extracted.")
        return

    print("🔹 Sending data to AI for enhancement...")
    improved_resume_json = modify_resume_with_ai(job_desc, resume_text)

    try:
        structured_data = json.loads(improved_resume_json)  # Ensure valid JSON
        save_to_pdf(improved_resume_json, output_pdf)
    except json.JSONDecodeError:
        print("❌ Error: AI returned invalid JSON. Saving as plain text instead.")
        save_to_pdf(improved_resume_json, output_pdf)

    
    if not improved_resume_json or "AI API not responding" in improved_resume_json:
        print("❌ Error: AI failed to generate an improved resume. Writing fallback message to PDF.")
    
    save_to_pdf(improved_resume_json, output_pdf)