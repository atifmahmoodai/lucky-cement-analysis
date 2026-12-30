import pandas as pd

d = pd.read_csv("data/financials.csv", index_col="Year")
r = pd.DataFrame(index=d.index)

sales = d["Turnover"]
profit = d["Profit after taxation"]
equity = d["Share Capital & Reserves"]
liabilities = d["Non Current Liabilities"] + d["Current Liabilities"]

r["Sales Growth %"] = sales.pct_change() * 100
r["Gross Margin %"] = d["Gross Profit"] / sales * 100
r["Operating Margin %"] = d["Operating Profit"] / sales * 100
r["Net Margin %"] = profit / sales * 100
r["Current Ratio"] = d["Current Assets"] / d["Current Liabilities"]
r["Liabilities to Equity"] = liabilities / equity
r["ROE %"] = profit / equity.rolling(2).mean() * 100
r["ROA %"] = profit / d["Total Assets"].rolling(2).mean() * 100
r["Other Income % of PBT"] = -d["(Other Income)/Charges"] / d["Profit before taxation"] * 100

d.join(r.round(2)).to_csv("data/powerbi_data.csv")
print(r.round(2).T.to_string())