-- Delay rate per airline and origin, ranked inside each origin
SELECT f.origin, a.airline, COUNT(f.delayed) AS flights,
       CAST(AVG(100.0 * f.delayed) AS decimal(5,1)) AS delayed_pct,
       RANK() OVER (PARTITION BY f.origin ORDER BY AVG(1.0 * f.delayed) DESC) AS worst_rank
FROM dbo.fact_flights AS f
JOIN dbo.dim_airline AS a ON a.carrier = f.carrier
GROUP BY f.origin, a.airline
HAVING COUNT(f.delayed) >= 500
ORDER BY f.origin, worst_rank;
