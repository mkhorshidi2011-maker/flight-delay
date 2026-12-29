WITH m AS (
    SELECT [month], AVG(100.0 * delayed) AS delayed_pct, SUM(cancelled) AS cancelled
    FROM dbo.fact_flights
    GROUP BY [month]
)
SELECT [month], CAST(delayed_pct AS decimal(5,1)) AS delayed_pct,
       CAST(delayed_pct - LAG(delayed_pct) OVER (ORDER BY [month]) AS decimal(5,1)) AS change_points,
       cancelled
FROM m
ORDER BY [month];
