import os
from PyPDF2 import PdfReader, PdfWriter
from datetime import datetime

# Input file and output folder
input_pdf = "Telangana_MBBS_Allocation.pdf"
output_folder = "College_Wise_Files"
os.makedirs(output_folder, exist_ok=True)

# This Read the input PDF
reader = PdfReader(input_pdf)
content = "".join([page.extract_text() for page in reader.pages])

# Split college sections using "COLL ::"
college_sections = content.split("COLL ::")[1:]

# Store metadata for the table using the list
metadata = []

# Process each college section
for section in college_sections:
    lines = section.strip().splitlines()
    college_code = lines[0].split()[0]  # This Extract college code (e.g., AIMD)
    college_content = "\n".join(lines)

    # It will Create a PDF for each college
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    output_file = os.path.join(output_folder, f"{college_code}.pdf")
    with open(output_file, "wb") as pdf_file:
        writer.write(pdf_file)

    # Collect metadata
    last_modified = datetime.fromtimestamp(os.path.getmtime(output_file)).strftime('%d %b %Y')
    file_size = os.path.getsize(output_file) // 1024    # File size in KB
    metadata.append((college_code, last_modified, f"{file_size} KB"))

# Print output in the desired format
print(f"{'File Name':<15} {'Last Modified':<20} {'File Size':<10}")
print("-" * 40)
for code, modified, size in metadata:
    print(f"{code:<15} {modified:<20} {size:<10}")
