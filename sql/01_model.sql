USE FlightDelays;
GO
CREATE INDEX ix_weather ON dbo.weather (origin, time_hour);
GO
-- Cancelled flights are those with no departure time.
CREATE OR ALTER VIEW dbo.fact_flights AS
SELECT DATEFROMPARTS(f.[year], f.[month], f.[day]) AS flight_date,
       f.[month], f.[hour] AS sched_hour, f.carrier, f.origin, f.dest, f.distance,
       f.dep_delay, f.arr_delay,
       CASE WHEN f.dep_time IS NULL THEN 1 ELSE 0 END AS cancelled,
       CASE WHEN f.dep_time IS NULL THEN NULL
            WHEN f.dep_delay > 15 THEN 1 ELSE 0 END AS delayed,
       w.precip, w.visib, w.wind_speed
FROM dbo.flights AS f
LEFT JOIN (SELECT origin, time_hour, AVG(precip) AS precip, AVG(visib) AS visib,
                  AVG(wind_speed) AS wind_speed
           FROM dbo.weather GROUP BY origin, time_hour) AS w
       ON w.origin = f.origin AND w.time_hour = f.time_hour;
GO
CREATE OR ALTER VIEW dbo.dim_airline AS
SELECT carrier, name AS airline FROM dbo.airlines;
GO
CREATE OR ALTER VIEW dbo.dim_airport AS
SELECT faa AS airport_code, name AS airport FROM dbo.airports;
GO
