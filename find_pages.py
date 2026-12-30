import pdfplumber

words = ["six year", "horizontal analysis", "vertical analysis",
         "statement of profit or loss", "statement of financial position"]

with pdfplumber.open("data/lucky_annual.pdf") as pdf:
    for number, page in enumerate(pdf.pages, start=1):
        text = (page.extract_text() or "").lower()
        found = [w for w in words if w in text]
        if found:
            print(number, found)