
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Image, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os

pdf = SimpleDocTemplate(
    "Retail_Sales_Project_Report.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
story = []

# Title
story.append(Paragraph(
    "RETAIL SALES DATA ANALYSIS",
    styles["Title"]
))
story.append(Spacer(1, 20))

# Project Overview
story.append(Paragraph("1. Project Overview", styles["Heading1"]))
story.append(Paragraph(
    "This project analyses retail sales data using Python. "
    "The objective is to understand sales performance, "
    "customer purchasing patterns and product categories.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Dataset
story.append(Paragraph("2. Dataset Information", styles["Heading1"]))
story.append(Paragraph(
    "The dataset contains retail transaction records. "
    "Data cleaning, analysis and visualization were "
    "performed using Python libraries.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Findings
story.append(Paragraph("3. Key Findings", styles["Heading1"]))

with open("Retail_Sales_Final_Report.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

for line in lines:
    if line.strip() and not line.startswith("="):
        story.append(Paragraph(line.strip(), styles["BodyText"]))
        story.append(Spacer(1, 6))

# Visualizations
story.append(PageBreak())
story.append(Paragraph("4. Data Visualizations", styles["Heading1"]))

images = [
    "category_sales.png",
    "gender_distribution.png",
    "sales_distribution.png",
    "age_distribution.png"
]

for image_path in images:
    if os.path.exists(image_path):
        story.append(Image(
            image_path,
            width=6 * inch,
            height=3.5 * inch
        ))
        story.append(Spacer(1, 15))

# Conclusion
story.append(Paragraph("5. Conclusion", styles["Heading1"]))
story.append(Paragraph(
    "The project demonstrates how data science techniques "
    "can be applied to real-world retail data. The analysis "
    "helps understand customer behaviour and sales trends.",
    styles["BodyText"]
))

# Tools
story.append(Paragraph("6. Tools Used", styles["Heading1"]))
story.append(Paragraph(
    "Python, Pandas, Matplotlib, Seaborn and ReportLab.",
    styles["BodyText"]
))

pdf.build(story)

print("PDF report created successfully!")
