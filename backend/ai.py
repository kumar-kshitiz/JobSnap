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


def save_to_pdf(text, output_pdf):
    """Save modified text into a new PDF with proper word wrapping and bold headings."""
    if not text.strip():
        print("❌ Error: No text provided to save in PDF.")
        return

    try:
        # Ensure directory exists
        output_dir = os.path.dirname(output_pdf)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)  # Create the missing directory

        doc = fitz.open()
        page = doc.new_page()
        font_size = 12
        bold_font = "times-bold"
        regular_font = "times-roman"

        y = 50  # Initial vertical position

        text_blocks = text.split("\n")
        for block in text_blocks:
            block = block.strip()
            if not block:
                continue

            is_heading = len(block.split()) <= 5 or block.endswith(":")  # Identify headings
            page.insert_text(
                (50, y), block,
                fontsize=14 if is_heading else font_size,
                fontname=bold_font if is_heading else regular_font
            )
            y += 20  # Move to next line

            if y > 750:  # Avoid text overflow, create a new page
                page = doc.new_page()
                y = 50

        doc.save(output_pdf)
        doc.close()

        # ✅ Verify if the file was created
        if os.path.exists(output_pdf):
            print(f"✅ Updated resume saved successfully: {output_pdf}")
        else:
            print(f"❌ Error: File was not created at {output_pdf}")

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
    improved_resume = modify_resume_with_ai(job_desc, resume_text)
    
    if not improved_resume or "AI API not responding" in improved_resume:
        print("❌ Error: AI failed to generate an improved resume. Writing fallback message to PDF.")
    
    save_to_pdf(improved_resume, output_pdf)