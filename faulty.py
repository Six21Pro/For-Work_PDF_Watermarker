pip install pymupdf

import fitz  # PyMuPDF

# File paths
input_pdf = "20251023_DailyCalendar.pdf"
output_pdf = "output_modified2.pdf"

# Text to find and replace
search_text = "Type"
replace_text = "VOLVO"

# Open the PDF
doc = fitz.open(input_pdf)

for page in doc:
    # Search for the text
    text_instances = page.search_for(search_text)

    for inst in text_instances:
        # Cover the old text with a white rectangle
        page.draw_rect(inst, color=(1, 1, 1), fill=(1, 1, 1))

        # Insert the new text at the same position
        page.insert_text(inst[:2], replace_text, fontsize=7.5, color=(0, 0, 0))

# Save the modified PDF
doc.save(output_pdf)
print("Finished")
