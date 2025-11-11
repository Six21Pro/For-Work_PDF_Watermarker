from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from PyPDF2 import PdfReader, PdfWriter


from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
#from reportlab.pdfgen import canvas
#from reportlab.lib.pagesizes import letter
import os



import pdfplumber

search_term = "Referendum"
coordinates = []
xs = []
ys = []

with pdfplumber.open("Full_Statement-of-Votes-Cast-by-Precincts - Copy.pdf") as pdf:
    for page_num, page in enumerate(pdf.pages):
        words = page.extract_words()
        for word in words:
            # Print keys once to debug if needed
            # print(word)  # Uncomment to inspect structure
            if word.get('text') == search_term:
                x = word.get('x0')  # 'x0' is the left edge
                y = word.get('top')  # 'top' is the vertical position from the top
                xs.append(x+121.5)
                ys.append(y)
                coordinates.append((page_num + 1, x, y))

# Output the results
for page, x, y in coordinates:
    print(f"Found '{search_term}' on page {page} at x={x}, y={y}")
    xs.append({x})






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
    x=xs[0],                 # Horizontal position (in points)
    y=ys[0]-510.5,                 # Vertical position (in points)
    x2=xs[1], y2=ys[0]-510.5-54.5,

    font_size=9,          # Font size
    angle=0,              # Rotation angle
    opacity=1.0            # Transparency (0.0 to 1.0)
)

y3=ys[2]+542.4
#y4=y3+54.4
#print(y3)

# === Customize these values ===
create_watermark2(
    output_path="watermark2.pdf",

    text3 = "David Wecht",    
    text4 = "Alice Beck Dubow",    
    text5 = "Michael H Wojcik",    
    text6 = "Jon Mark",

    x3=xs[2], y3=ys[2]+542.4,
    x4=xs[3], y4=y3-54.4,
    x5=xs[4], y5=y3-(54.4*2),
    x6=xs[5], y6 = y3-(54.4*3),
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
os.remove("output_watermarked.pdf")
