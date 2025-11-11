from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from PyPDF2 import PdfReader, PdfWriter


from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
#from reportlab.pdfgen import canvas
#from reportlab.lib.pagesizes import letter

# Register Arial Bold
pdfmetrics.registerFont(TTFont('Arial-Bold', 'arialbd.ttf'))


# Step 1: Create the watermark PDF
def create_watermark(output_path, text1,text2, x, y,x2,y2, font_size=36, angle=45, opacity=0.3):
    c = canvas.Canvas(output_path, pagesize=letter)
    c.setFont("Arial-Bold", font_size)
    c.setFillAlpha(opacity)
    c.saveState()
    c.translate(x, y)
    c.rotate(angle)
    c.drawString(0, 0, text1)
    c.restoreState()


    c.saveState()
    c.translate(x2, y2)
    c.rotate(angle)
    c.drawString(0, 0, text2)
    c.restoreState()

    c.save()

# Step 1.2: Create the second watermark PDF
def create_watermark2(output_path, text3,text4,text5,text6,x3,y3,x4,y4,x5,y5,x6,y6, font_size=36, angle=45, opacity=0.3):
    c = canvas.Canvas(output_path, pagesize=letter)
    c.setFont("Arial-Bold", font_size)
    c.setFillAlpha(opacity)
    c.saveState()
    c.translate(x5, y5)
    c.rotate(angle)
    c.drawString(0, 0, text5)
    c.restoreState()


    c.saveState()
    c.translate(x6, y6)
    c.rotate(angle)
    c.drawString(0, 0, text6)
    c.restoreState()


    c.saveState()
    c.translate(x3, y3)
    c.rotate(angle)
    c.drawString(0, 0, text3)
    c.restoreState()


    c.saveState()
    c.translate(x4, y4)
    c.rotate(angle)
    c.drawString(0, 0, text4)
    c.restoreState()




    c.save()

# Step 2: Apply watermark to specific pages
def add_watermark_to_specific_pages(input_pdf, output_pdf, watermark_pdf, target_pages):
    reader = PdfReader(input_pdf)
    watermark = PdfReader(watermark_pdf).pages[0]
    #watermark2 = PdfReader(watermark2_pdf).pages[0]
    writer = PdfWriter()

    for i, page in enumerate(reader.pages):
        if i in target_pages:
            page.merge_page(watermark)
            #page.merge_page(watermark2)
        writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)

# === Customize these values ===
create_watermark(
    output_path="watermark.pdf",
    text1="Christine Donohue ",   # Your watermark text1
    text2 = "Kevin M Dougherty",
    x=220,                 # Horizontal position (in points)
    y=136.5,                 # Vertical position (in points)
    x2=220, y2=82.00,

    font_size=9,          # Font size
    angle=0,              # Rotation angle
    opacity=1.0            # Transparency (0.0 to 1.0)
)

# === Customize these values ===
create_watermark2(
    output_path="watermark2.pdf",

    text3 = "David Wecht",    
    text4 = "Alice Beck Dubow",    
    text5 = "Michael H Wojcik",    
    text6 = "Jon Mark",

    x3=220, y3=663,
    x4=220, y4=610,
    x5=220, y5=556,
    x6=225, y6 = 500,
    font_size=9,          # Font size
    angle=0,              # Rotation angle
    opacity=1.0            # Transparency (0.0 to 1.0)
)

add_watermark_to_specific_pages(
    input_pdf="Full_Statement-of-Votes-Cast-by-Precincts - Copy.pdf",                     # Your original PDF
    output_pdf="output_watermarked.pdf",       # Final output
    watermark_pdf="watermark.pdf",             # Watermark file created above

    target_pages=[18]                     # Pages to watermark (0-indexed)
)

add_watermark_to_specific_pages(
    input_pdf="output_watermarked.pdf",                     # Your original PDF#switch to oupput_watermark_pdf
    output_pdf="final_watermarked.pdf",       # Final output
    watermark_pdf="watermark2.pdf",             # Watermark file created above

    target_pages=[19]                     # Pages to watermark (0-indexed)
)
