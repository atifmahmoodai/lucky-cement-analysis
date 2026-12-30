import pandas as pd

d = pd.DataFrame({
    "Source": ["Dividends", "Mutual funds and investments", "Exchange gain",
               "Islamic bank deposits", "Scrap, disposals, electricity"],
    "2024": [10.634, 4.845, 0.236, 0.698, 0.161],
    "2025": [12.700, 6.407, 0.540, 0.277, 0.542],
})
d.melt("Source", var_name="Year", value_name="PKR bn").to_csv(
    "data/other_income.csv", index=False)
print(d[["2024", "2025"]].sum().round(2))