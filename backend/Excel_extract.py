import pandas as pd
import os
from fpdf import FPDF
from ai import process_pdfs  # Import function from ai.py

def generate_job_description_pdf(job_role, skills, output_dir, index):
    """Generate a PDF containing the job description."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", style='B', size=16)
    pdf.cell(200, 10, "Job Role & Skills", ln=True, align='C')
    pdf.ln(10)

    pdf.set_font("Arial", style='', size=12)
    pdf.cell(200, 10, f"Job Role: {job_role}", ln=True)
    pdf.ln(5)
    pdf.multi_cell(0, 10, f"Skills: {skills}")

    job_desc_pdf = os.path.join(output_dir, f"job_desc_{index + 1}.pdf")
    pdf.output(job_desc_pdf)
    return job_desc_pdf

def process_excel(file_path, output_dir, index, base_resume):
    """Extract a single job entry from the Excel file and generate an updated resume."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    df = pd.read_excel(file_path)
    if "Position" not in df.columns or "Skills" not in df.columns:
        print("❌ Error: Excel file must contain 'Position' and 'Skills' columns.")
        return

    if index < 0 or index >= len(df):
        print(f"❌ Error: Index {index} is out of range.")
        return

    row = df.iloc[index]
    job_role = row["Position"]
    skills = row["Skills"]

    print(f"🔹 Processing job entry {index + 1}: {job_role}")

    # Generate the job description PDF
    job_desc_pdf = generate_job_description_pdf(job_role, skills, output_dir, index)

    # Output file for updated resume
    output_pdf = os.path.join(output_dir, f"Company_resume.pdf")

    # Process with AI
    process_pdfs(job_desc_pdf, base_resume, output_pdf)

    print(f"✅ Updated resume saved: {output_pdf}")

if __name__ == "__main__":
    excel_file = "filtered_jobs.xlsx"  # Your Excel file
    output_directory = "output_pdfs"
    base_resume = "uploads/resume.pdf"  # Your base resume PDF
    job_index = int(input("Enter the job index: "))  # Take user input for index

    process_excel(excel_file, output_directory, job_index, base_resume)
