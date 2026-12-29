# Flight Delay Analysis (real data)

What is associated with departure delays at New York's airports? Data: all 336,776
departures from EWR, JFK and LGA in 2013, from the public
[nycflights13](https://pypi.org/project/nycflights13/) package (CC0).

SQL Server (T-SQL) builds a star schema and reports, Python runs hypothesis tests and a
logistic regression, and Power BI presents the result.

Results: [findings](reports/findings.md)

## Run (Windows, local SQL Server)
Needs Python 3.12+, SQL Server (Developer or Express) and ODBC Driver 18.
The default server is `localhost`. For Express, first run
`$env:SQLSERVER = "localhost\SQLEXPRESS"` in PowerShell.

```
pip install -r requirements.txt
python src/load.py
python src/analyze.py
```
`load.py` creates the `FlightDelays` database and replaces its tables on every run.
"# flight-delay" 
