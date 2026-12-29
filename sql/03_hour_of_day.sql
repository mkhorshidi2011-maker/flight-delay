SELECT sched_hour, COUNT(delayed) AS flights,
       CAST(AVG(100.0 * delayed) AS decimal(5,1)) AS delayed_pct,
       CAST(AVG(dep_delay) AS decimal(6,1)) AS avg_delay_min
FROM dbo.fact_flights
GROUP BY sched_hour
HAVING COUNT(delayed) >= 100
ORDER BY sched_hour;
