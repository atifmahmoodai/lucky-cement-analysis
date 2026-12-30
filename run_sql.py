import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")
for name in ["financials", "comparison"]:
    pd.read_csv(f"data/{name}.csv").to_sql(name, con, index=False)

with open("queries.sql", encoding="utf-8") as f:
    for query in f.read().split(";"):
        if query.strip():
            print(query.strip().splitlines()[0])
            print(pd.read_sql(query, con).to_string(index=False), "\n")