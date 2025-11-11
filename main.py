# import pdfplumber
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import letter

# input_pdf = "Full_Statement-of-Votes-Cast-by-Precincts.pdf"
# output_pdf = "output.pdf"
# text_to_replace = "Referendum"
# replacement_text = "Hyundai"

# with pdfplumber.open(input_pdf) as pdf:
#     c = canvas.Canvas(output_pdf, pagesize=letter)

#     for page_num, page in enumerate(pdf.pages):
#         width, height = page.width, page.height
#         c.setPageSize((width, height))

#         words = page.extract_words()
#         for word in words:
#             text = word['text']
#             x, y = word['x0'], word['top']
#             if text == text_to_replace:
#                 c.drawString(x, height - y, replacement_text)
#             else:
#                 c.drawString(x, height - y, text)

#         c.showPage()

#     c.save()
