# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import letter
# from PyPDF2 import PdfReader, PdfWriter


# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# #from reportlab.pdfgen import canvas
# #from reportlab.lib.pagesizes import letter

# # Register Arial Bold
# pdfmetrics.registerFont(TTFont('Arial-Bold', 'arialbd.ttf'))


# # Step 1: Create the watermark PDF
# def create_watermark(output_path, text, x, y, font_size=36, angle=45, opacity=0.3):
#     c = canvas.Canvas(output_path, pagesize=letter)
#     c.setFont("Arial-Bold", font_size)
#     c.setFillAlpha(opacity)
#     c.saveState()
#     c.translate(x, y)
#     c.rotate(angle)
#     c.drawString(0, 0, text)
#     c.restoreState()
#     c.save()

# # Step 2: Apply watermark to specific pages
# def add_watermark_to_specific_pages(input_pdf, output_pdf, watermark_pdf, target_pages):
#     reader = PdfReader(input_pdf)
#     watermark = PdfReader(watermark_pdf).pages[0]
#     writer = PdfWriter()

#     for i, page in enumerate(reader.pages):
#         if i in target_pages:
#             page.merge_page(watermark)
#         writer.add_page(page)

#     with open(output_pdf, "wb") as f:
#         writer.write(f)

# # === Customize these values ===
# create_watermark(
#     output_path="watermark.pdf",
#     text="CHEESE BURGER",   # Your watermark text
#     x=220,                 # Horizontal position (in points)
#     y=136.5,                 # Vertical position (in points)
#     font_size=9,          # Font size
#     angle=0,              # Rotation angle
#     opacity=1.0            # Transparency (0.0 to 1.0)
# )

# add_watermark_to_specific_pages(
#     input_pdf="Full_Statement-of-Votes-Cast-by-Precincts - Copy.pdf",                     # Your original PDF
#     output_pdf="output_watermarked.pdf",       # Final output
#     watermark_pdf="watermark.pdf",             # Watermark file created above
#     target_pages=[18]                     # Pages to watermark (0-indexed)
# )
