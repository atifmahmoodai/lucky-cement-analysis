\# Lucky Cement: Financial Performance Analysis (FY2020-2025)



\*\*Question:\*\* How strong is Lucky Cement's performance, what drives it, and how does it compare with DG Khan Cement?



\## Key findings

\- Sales grew from PKR 41.9bn to PKR 124.5bn.

\- FY2025 gross margin was 34.3% (DG Khan: 25.7%) and ROE 20.5% (DG Khan: 10.2%).

\- Dividends and investment income equalled 40% of FY2025 pre-tax profit.



\## Dashboard

!\[Executive summary](reports/page1.png)

!\[Performance](reports/page2.png)

!\[Financial health](reports/page3.png)

!\[Other income](reports/page4.png)

!\[ROE drivers](reports/page5.png)

!\[Peer comparison](reports/page6.png)



\## Tools

Python (pandas, pdfplumber, numpy),MCP, SQL (SQLite), Power BI, Ollama (Qwen 2.5 3B, Llama 3.2 3B, BGE-M3)



\## Data checks

\- Lucky's balance sheet and profit totals were checked for all six years.

\- The AI draft gave a wrong year and a wrong trend direction, and garbled numbers. I corrected it by hand.



\## Run order

extract.py, ratios.py, dupont.py, dividends.py, other\_income.py, compare.py, run\_sql.py



\## Document Q\&A (RAG)

Local embeddings (BGE-M3) and Llama 3.2 3B answer questions about the annual report.



\- Version 1 scored 11 of 20 after manual review.

\- Keyword matching improved retrieval in early tests, but answers got worse, so I kept version 1.

\- It is experimental. Check every figure against the report.



\## MCP server

`mcp\_server.py` lets Claude Desktop query the checked comparison data with two read-only tools.



!\[MCP demo](reports/mcp.png)



\## Limitations

\- Unconsolidated figures and one peer only.

\- Some DG Khan values come from its published ratio tables.

\- DG Khan's equity includes large fair value gains, which lowers its ROE.



Source: each company's Annual Report 2025. Independent project, not affiliated with either company.

