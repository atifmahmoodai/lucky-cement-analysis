import re
import pdfplumber

with pdfplumber.open("data/lucky_annual.pdf") as pdf:
    for number, page in enumerate(pdf.pages, start=1):
        for line in (page.extract_text() or "").splitlines():
            if re.match(r"\s*(\d+\.?\s+)?other income\b", line, re.I):
                print(number, line)
                page.to_image(resolution=150).save(f"reports/page_note_{number}.png")
                break