from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from PyPDF2 import PdfReader, PdfWriter


from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
#from reportlab.pdfgen import canvas
#from reportlab.lib.pagesizes import letter
import os



import pdfplumber

# Register Arial Bold
pdfmetrics.registerFont(TTFont('Arial-Bold', 'arialbd.ttf'))

search_term = ["Referendum","Referendum #2","Referendum #3","Referendum #4","Referendum #5","Referendum #6"]
search_term2 = "Referendum"
coordinates = []
pages = []
xs = []
ys = []
judges = ["Christine Donohue", "Kevin M Dougherty", "David Wecht","Alice Beck Dubow", "Michael H Wojcik", "Jon Mark"]
judgeNumber = 0


def copy_pdf(input_path, output_path):
    reader = PdfReader(input_path)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"Copied '{input_path}' to '{output_path}'")


input_file = input("Input file name: ")
output_file = input("Please input outfile name: ")
copy_pdf(input_file, output_file)


copy_pdf(input_file,output_file)

def judgeChange(judgeNumber):
    return (judgeNumber + 1) % len(judges)






# Step 1.3: Create the watermark PDF based on how many pages we need
def create_watermark3(output_path, text, x, y, font_size=36, angle=45, opacity=0.3):
    c = canvas.Canvas(output_path, pagesize=letter)
    c.setFont("Arial-Bold", font_size)
    c.setFillAlpha(opacity)
    c.saveState()
    c.translate(x, y)
    c.rotate(angle)
    c.drawString(0, 0, text)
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

with pdfplumber.open(output_file) as pdf:
    judgeNumber = 0
    for page_num, page in enumerate(pdf.pages):
        words = page.extract_words()
        for word in words:
            # Print keys once to debug if needed
            # print(word)  # Uncomment to inspect structure

            if word.get('text') == search_term2:
                x = word.get('x0')  # 'x0' is the left edge


                page_height = letter[1]


                y = page_height - word.get('top')  # Convert to bottom-left origin

                xs.append(x+121.5)
                ys.append(y-7)
                coordinates.append((page_num + 1, x, y))
                pages.append(page_num)
                create_watermark3("watermark3.pdf",judges[judgeNumber],x+340,y-7,font_size=9,angle=0,opacity=1.0)#NOTICE X AND Y PLUS POSITIONAL POINTS

                add_watermark_to_specific_pages(input_pdf=output_file,output_pdf=output_file,watermark_pdf="watermark3.pdf",target_pages=[page_num])

                judgeNumber = judgeChange(judgeNumber)

# Output the results
for page, x, y in coordinates:
    print(f"Found '{search_term[0]}' on page {page} at x={x}, y={y}")
    xs.append({x})
print(f'Created file {output_file}')


