-- 1. Lucky: year-on-year sales growth
SELECT Year,
       ROUND(100.0 * (Turnover - LAG(Turnover) OVER (ORDER BY Year))
             / LAG(Turnover) OVER (ORDER BY Year), 2) AS growth_pct
FROM financials;

-- 2. Gross margin gap between the two companies
SELECT l.Year,
       ROUND(l."Gross Margin %" - d."Gross Margin %", 2) AS gap_points
FROM comparison l
JOIN comparison d ON l.Year = d.Year
WHERE l.Company = 'Lucky Cement' AND d.Company = 'DG Khan Cement'
ORDER BY l.Year;

-- 3. Rank companies by ROE in each year
SELECT Year, Company, "ROE %",
       RANK() OVER (PARTITION BY Year ORDER BY "ROE %" DESC) AS roe_rank
FROM comparison
WHERE Year >= 2021;

-- 4. Six-year average gross margin
SELECT Company, ROUND(AVG("Gross Margin %"), 2) AS avg_gross_margin
FROM comparison
GROUP BY Company;