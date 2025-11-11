#THIS IS CREATIG A PDF  TO WORD TO A PDF BUT NOT REPLACING TEXT
from pdf2docx import Converter
from docx import Document
from docx2pdf import convert
import os

# Step 1: Convert PDF to DOCX
def pdf_to_docx(pdf_path, docx_path):
    cv = Converter(pdf_path)
    cv.convert(docx_path, start=0, end=None)
    cv.close()

# Step 2: Replace text in DOCX
def replace_text_in_docx(docx_path, replacements):
    doc = Document(docx_path)
    for p in doc.paragraphs:
        for old, new in replacements.items():
            if old in p.text:
                p.text = p.text.replace(old, new)
    doc.save(docx_path)

# Step 3: Convert DOCX back to PDF
def docx_to_pdf(docx_path, output_pdf_path):
    convert(docx_path, output_pdf_path)

# Example usage
pdf_input = "Full_Statement-of-Votes-Cast-by-Precincts.pdf"
docx_temp = "temp.docx"
pdf_output = "outpuPDFWPDF.pdf"
replacements = {
    "Referendum": "Hyundai",
    "Statewide": "SmallCar"
}

pdf_to_docx(pdf_input, docx_temp)
replace_text_in_docx(docx_temp, replacements)
docx_to_pdf(docx_temp, pdf_output)

# Optional: Clean up temp file
#os.remove(docx_temp)
print("Finished")