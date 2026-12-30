import json
from pathlib import Path
import pandas as pd
from mcp.server.mcpserver import MCPServer

DATA = Path(__file__).parent / "data"
mcp = MCPServer("cement-analysis")

def records(df):
    return json.loads(df.to_json(orient="records"))

@mcp.tool()
def list_metrics() -> list[str]:
    """List the metrics available for comparing the two cement companies."""
    df = pd.read_csv(DATA / "comparison.csv")
    return [c for c in df.columns if c not in ("Year", "Company")]

@mcp.tool()
def compare_companies(metric: str, year: int = 2025) -> list[dict]:
    """Compare Lucky Cement and DG Khan Cement on one metric for a fiscal
    year from 2020 to 2025. Unconsolidated figures. Call list_metrics first."""
    df = pd.read_csv(DATA / "comparison.csv")
    if metric not in df.columns or year not in df["Year"].values:
        raise ValueError("Unknown metric or year")
    return records(df[df["Year"] == year][["Company", "Year", metric]])

if __name__ == "__main__":
    mcp.run()