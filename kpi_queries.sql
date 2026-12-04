-- SQLite/PostgreSQL-compatible. Table: complaints (load output/Consumer_Complaints_cleaned.csv)
-- Column names with spaces are quoted.

-- 1 Total complaints
SELECT COUNT(*) AS total_complaints FROM complaints;

-- 2 Annual volume + 12 YoY change
WITH a AS (SELECT "Year" yr, COUNT(*) n FROM complaints GROUP BY "Year")
SELECT yr, n, n - LAG(n) OVER (ORDER BY yr) AS yoy_change,
       ROUND(100.0*(n - LAG(n) OVER (ORDER BY yr))/LAG(n) OVER (ORDER BY yr),1) AS yoy_pct
FROM a ORDER BY yr;

-- 3 Monthly volume
SELECT "Year-Month", COUNT(*) n FROM complaints GROUP BY 1 ORDER BY 1;

-- 4 + 7 Product volume and % of total
SELECT "Product", COUNT(*) n, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM complaints),2) pct
FROM complaints GROUP BY 1 ORDER BY n DESC;

-- 5 Issue volume
SELECT "Issue", COUNT(*) n FROM complaints GROUP BY 1 ORDER BY n DESC;

-- 6 Sub-product / sub-issue
SELECT "Product","Sub-product (clean)", COUNT(*) n FROM complaints GROUP BY 1,2 ORDER BY n DESC;
SELECT "Issue","Sub-issue (clean)", COUNT(*) n FROM complaints GROUP BY 1,2 ORDER BY n DESC;

-- 8 Company response distribution
SELECT "Company response to consumer", COUNT(*) n,
       ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM complaints),2) pct
FROM complaints GROUP BY 1 ORDER BY n DESC;

-- 9 Timely response % (denominator = valid Yes/No only) + excluded count
SELECT SUM("Timely response?"='Yes') yes_n, SUM("Timely response?"='No') no_n,
       COUNT(*) FILTER (WHERE "Timely response?" IN ('Yes','No')) AS denominator,
       ROUND(100.0*SUM("Timely response?"='Yes')/COUNT(*) FILTER (WHERE "Timely response?" IN ('Yes','No')),2) AS timely_pct,
       COUNT(*) FILTER (WHERE "Timely response?" IS NULL) AS excluded_blank
FROM complaints;

-- 10 In progress
SELECT COUNT(*) FROM complaints WHERE "Company response to consumer"='In progress';

-- 11 CFPB forwarding interval (NOT company response time)
SELECT ROUND(AVG("Forwarding interval (days)"),3) mean_days, MAX("Forwarding interval (days)") max_days FROM complaints;
-- median (PostgreSQL): SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY "Forwarding interval (days)") FROM complaints;
-- median (SQLite):
SELECT AVG(v) AS median_days FROM (SELECT "Forwarding interval (days)" v FROM complaints ORDER BY v
  LIMIT 2 - (SELECT COUNT(*) FROM complaints) % 2 OFFSET (SELECT (COUNT(*)-1)/2 FROM complaints));

-- Forwarding interval by product and long-interval flag
SELECT "Product", COUNT(*) n, ROUND(AVG("Forwarding interval (days)"),2) mean_days, MAX("Forwarding interval (days)") max_days,
       SUM("Long interval flag (>p99)") long_n
FROM complaints GROUP BY 1 ORDER BY mean_days DESC;
