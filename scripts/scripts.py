from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import sys
import os

# INPUT FILE
input_file = sys.argv[1]

# OUTPUT PDF PATH
output_path = "/home/bioinfo6/Utsav_Worl/saas-project/backend/output.pdf"

# Dummy parsed data (replace later with real parser)
mutations = [
    ["Gene", "Variant", "VAF (%)", "Clinical Significance"],
    ["JAK2", "V617F", "65.2", "Pathogenic"],
    ["TP53", "R175H", "32.1", "Likely Pathogenic"],
    ["MYC", "Amplification", "—", "Oncogenic activation"]
]

# Create PDF
doc = SimpleDocTemplate(output_path)
styles = getSampleStyleSheet()

content = []

# 🧬 TITLE
content.append(Paragraph("<b>Genomic Analysis Report</b>", styles["Title"]))
content.append(Spacer(1, 12))

# 🧾 SAMPLE INFO
content.append(Paragraph("<b>Sample Information</b>", styles["Heading2"]))
content.append(Paragraph(f"Input File: {input_file}", styles["Normal"]))
content.append(Paragraph("Test Type: Targeted NGS Panel", styles["Normal"]))
content.append(Spacer(1, 12))

# 🧬 MUTATION TABLE
content.append(Paragraph("<b>Detected Variants</b>", styles["Heading2"]))
table = Table(mutations)

table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.grey),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),

    ('GRID', (0,0), (-1,-1), 1, colors.black),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),

    ('ALIGN', (2,1), (2,-1), 'CENTER')
]))

content.append(table)
content.append(Spacer(1, 12))

# 📊 INTERPRETATION
content.append(Paragraph("<b>Interpretation</b>", styles["Heading2"]))
content.append(Paragraph(
    "The JAK2 V617F mutation is commonly associated with myeloproliferative neoplasms. "
    "TP53 mutation suggests potential disease progression risk. MYC amplification indicates oncogenic activation.",
    styles["Normal"]
))

content.append(Spacer(1, 20))

# 🏥 FOOTER
content.append(Paragraph("---- End of Report ----", styles["Normal"]))

# BUILD PDF
doc.build(content)

print("✅ Genomics PDF report generated")