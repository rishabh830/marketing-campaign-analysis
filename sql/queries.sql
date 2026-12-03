-- Q1. ROI, conversion rate and CPA by channel
SELECT channel,
       COUNT(*) AS campaigns,
       ROUND(SUM(spend), 0) AS total_spend,
       ROUND(SUM(revenue), 0) AS total_revenue,
       ROUND((SUM(revenue) - SUM(spend)) * 100.0 / SUM(spend), 1) AS roi_pct,
       ROUND(SUM(conversions) * 100.0 / SUM(clicks), 2) AS conv_rate_pct,
       ROUND(SUM(spend) / SUM(conversions), 2) AS cpa
FROM campaigns
GROUP BY channel
ORDER BY roi_pct DESC;

-- Q2. Top 5 campaigns by ROI
SELECT campaign_name, channel,
       ROUND(roi_pct, 1) AS roi_pct, ROUND(profit, 0) AS profit
FROM campaigns
ORDER BY roi_pct DESC
LIMIT 5;

-- Q3. Loss-making campaigns (ROAS below 1)
SELECT campaign_name, channel, ROUND(spend, 0) AS spend,
       ROUND(revenue, 0) AS revenue, roas
FROM campaigns
WHERE roas < 1
ORDER BY roas ASC;

-- Q4. Best campaign in each channel (window function)
SELECT channel, campaign_name, ROUND(roi_pct, 1) AS roi_pct, rank_in_channel
FROM (
    SELECT channel, campaign_name, roi_pct,
           RANK() OVER (PARTITION BY channel ORDER BY roi_pct DESC) AS rank_in_channel
    FROM campaigns
)
WHERE rank_in_channel = 1;

-- Q5. Quarterly revenue with growth vs previous quarter (LAG)
WITH q AS (
    SELECT quarter, SUM(revenue) AS revenue
    FROM campaigns
    GROUP BY quarter
)
SELECT quarter,
       ROUND(revenue, 0) AS revenue,
       ROUND(LAG(revenue) OVER (ORDER BY quarter), 0) AS prev_revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY quarter)) * 100.0
             / LAG(revenue) OVER (ORDER BY quarter), 1) AS growth_pct
FROM q
ORDER BY quarter;

-- Q6. Overspent campaigns by channel
SELECT channel,
       COUNT(*) AS overspent_campaigns,
       ROUND(SUM(spend - budget), 0) AS total_overspend
FROM campaigns
WHERE spend > budget
GROUP BY channel
ORDER BY total_overspend DESC;

-- Q7. ROI by campaign type
SELECT campaign_type,
       ROUND((SUM(revenue) - SUM(spend)) * 100.0 / SUM(spend), 1) AS roi_pct
FROM campaigns
GROUP BY campaign_type
ORDER BY roi_pct DESC;

-- Q8. Channels with ROI above the overall average (subquery)
SELECT channel,
       ROUND((SUM(revenue) - SUM(spend)) * 100.0 / SUM(spend), 1) AS roi_pct
FROM campaigns
GROUP BY channel
HAVING (SUM(revenue) - SUM(spend)) * 100.0 / SUM(spend) > (SELECT (SUM(revenue) - SUM(spend)) * 100.0 / SUM(spend) FROM campaigns)
ORDER BY roi_pct DESC;
