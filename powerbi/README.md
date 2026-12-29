# Power BI report
1. Get data > SQL Server: your server name, database `FlightDelays`. Load the views `fact_flights`, `dim_airline`, `dim_airport`.
2. Relationships: `dim_airline[carrier]` > `fact_flights[carrier]`,
   `dim_airport[airport_code]` > `fact_flights[origin]`.
3. Add the measures from `measures.dax`; format `Delayed %` as percentage.
4. Page 1: cards, line chart of Delayed % by `sched_hour`, column chart by `month`.
5. Page 2: bar chart by airline, matrix of airport by month, airport slicer.
6. Save as `flight_delays.pbix` here and add a screenshot to the main README.
