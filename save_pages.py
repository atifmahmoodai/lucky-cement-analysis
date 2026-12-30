import os
import pdfplumber

pages = [143, 147, 163, 164, 165, 172]
os.makedirs("reports", exist_ok=True)

with pdfplumber.open("data/lucky_annual.pdf") as pdf:
    for n in pages:
        pdf.pages[n - 1].to_image(resolution=120).save(f"reports/page_{n}.png")
        print("Saved page", n)