from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(auto=False,margin=0)

df = pd.read_csv("topics.csv")

for index, row in df.iterrows():
    pdf.add_page()
    pdf.set_font(family="Times",style="B", size=24)
    pdf.set_text_color(0,0,139)
    pdf.cell(w=0, h=24, txt=row["Topic"], align="L", ln=1)
    for i in range(27,298,10):
        pdf.line(10, i, 200, i)

    pdf.ln(250)
    pdf.set_font(family="Times", style="I", size=8)
    pdf.set_text_color(180,180,180)
    pdf.cell(0,10,row["Topic"],align="R")

    for i in range(row["Pages"] - 1):
        pdf.add_page()
        pdf.ln(277)
        pdf.set_font(family="Times", style="I", size=8)
        pdf.set_text_color(180, 180, 180)
        pdf.cell(0, 10, txt=row["Topic"], align="R")
        for i in range(0, 298, 10):
            pdf.line(10, i, 200, i)


pdf.output("output.pdf")