import os
import pandas as pd
import ollama

d = pd.read_csv("data/powerbi_data.csv", index_col="Year")
cols = ["Sales Growth %", "Gross Margin %", "Operating Margin %",
        "Net Margin %", "Current Ratio", "Liabilities to Equity",
        "ROE %", "ROA %", "Other Income % of PBT"]

prompt = f"""You are a financial analyst. Using only the data below, write
a short commentary on Lucky Cement in 4 bullets: growth, profitability,
financial health and one risk to investigate. Do not invent causes.
Years are fiscal years.

{d[cols].T.to_string()}"""

reply = ollama.generate(model="qwen2.5:3b", prompt=prompt,
                        options={"temperature": 0.1})
text = reply["response"]

os.makedirs("reports", exist_ok=True)
with open("reports/ai_draft.md", "w", encoding="utf-8") as f:
    f.write(text)
print(text)