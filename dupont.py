import pandas as pd

d = pd.read_csv("data/financials.csv", index_col="Year")
assets = d["Total Assets"].rolling(2).mean()
equity = d["Share Capital & Reserves"].rolling(2).mean()

r = pd.DataFrame(index=d.index)
r["Net Margin %"] = d["Profit after taxation"] / d["Turnover"] * 100
r["Asset Turnover"] = d["Turnover"] / assets
r["Equity Multiplier"] = assets / equity
r["ROE %"] = r["Net Margin %"] * r["Asset Turnover"] * r["Equity Multiplier"]

r = r.dropna().round(2)
r.to_csv("data/dupont.csv")
print(r.to_string())
