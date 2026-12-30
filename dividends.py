import pandas as pd

d = pd.DataFrame({
    "Year": [2022, 2023, 2024, 2025],
    "Lucky Core Industries": [2.0, 1.3, 3.0, 3.4],
    "LHL": [0.3, 0.2, 0.0, 0.0],
    "Yunus Energy": [0.2, 0.2, 0.2, 0.6],
    "Lucky Electric Power": [0.0, 0.0, 6.0, 6.0],
    "Lucky Motor": [1.0, 0.7, 1.4, 2.7],
})

long = d.melt("Year", var_name="Company", value_name="Dividend PKR bn")
long.to_csv("data/dividends.csv", index=False)
print(long.groupby("Year")["Dividend PKR bn"].sum().round(1))