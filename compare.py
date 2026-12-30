import pandas as pd

years = list(range(2020, 2026))
dg = pd.DataFrame({
    "Year": years, "Company": "DG Khan Cement",
    # DGKC Annual Report 2025, PDF page 108
    "Gross Margin %": [4.17, 17.89, 17.97, 14.70, 15.94, 25.74],
    "Net Margin %": [-5.68, 8.25, 5.12, -5.60, 0.82, 12.07],
    "ROE %": [-3.14, 5.31, 4.15, -5.42, 0.77, 10.18],
    "Current Ratio": [0.91, 0.91, 0.89, 0.80, 1.30, 1.85],
    # calculated from page 110 percentages
    "Liabilities to Equity": [0.94, 0.88, 0.95, 1.10, 0.82, 0.54],
})

lucky = pd.read_csv("data/powerbi_data.csv")
lucky["Company"] = "Lucky Cement"

both = pd.concat([lucky[dg.columns], dg])
both.to_csv("data/comparison.csv", index=False)
print(both[both["Year"] == 2025].set_index("Company").T)