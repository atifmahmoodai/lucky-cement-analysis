import re
import pdfplumber
import pandas as pd

wanted = {
    163: ["Share Capital & Reserves", "Non Current Liabilities", "Current Liabilities",
          "Non Current Assets", "Current Assets", "Total Assets"],
    164: ["Turnover", "Cost of Sales", "Gross Profit", "Distribution Cost",
          "Administrative Cost", "Operating Profit", "Finance Cost",
          "(Other Income)/Charges", "Profit before taxation", "Taxation",
          "Profit after taxation"],
}

def key(s):
    return s.replace(" ", "").lower()

def value(s):
    n = int(s.strip("()").replace(",", ""))
    return -n if s.startswith("(") else n

data = {}
with pdfplumber.open("data/lucky_annual.pdf") as pdf:
    for page, labels in wanted.items():
        for line in pdf.pages[page - 1].extract_text().splitlines():
            nums = re.findall(r"\(?\d[\d,]*\)?", line)
            for label in labels:
                if label not in data and key(line).startswith(key(label)) and len(nums) >= 6:
                    data[label] = [value(x) for x in nums[-6:]]

df = pd.DataFrame(data, index=range(2020, 2026))
df.index.name = "Year"
df.to_csv("data/financials.csv")
print(df.T.to_string())

def check(name, diff):
    print(name, "OK" if diff.abs().max() <= 5 else "CHECK")

check("Assets", df["Non Current Assets"] + df["Current Assets"] - df["Total Assets"])
check("Funding", df["Share Capital & Reserves"] + df["Non Current Liabilities"]
      + df["Current Liabilities"] - df["Total Assets"])
check("Gross profit", df["Turnover"] - df["Cost of Sales"] - df["Gross Profit"])
check("Net profit", df["Profit before taxation"] - df["Taxation"] - df["Profit after taxation"])