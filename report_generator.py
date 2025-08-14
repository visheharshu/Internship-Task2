from fpdf import FPDF
import csv

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.cell(200, 10, txt="Student Report", ln=True, align='C')
pdf.ln(10)

with open('data.csv', 'r') as file:
    reader = csv.reader(file)
    next(reader)  
    for row in reader:
        name, score = row
        pdf.cell(200, 10, txt=f"{name} scored {score}", ln=True)

pdf.output("report.pdf")
print("Report: report.pdf")


