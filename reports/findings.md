# Findings: NYC departures, 2013

- Flights in the data: 336,776; cancelled: 8,255
- Delayed more than 15 minutes (flown flights): 21.5%
- Evening (17:00 or later) vs earlier: 33.2% vs 16.8% (difference 16.4 points, 95% CI 16.0 to 16.7, p < 0.001, n = 94,998 and 231,917)
- Rain in the departure hour vs dry: 39.2% vs 20.3% (difference 18.8 points, 95% CI 18.2 to 19.5, p < 0.001, n = 21,086 and 305,829)

## Logistic regression (odds of delay)

| Term | Odds ratio | 95% CI |
|---|---|---|
| C(origin)[T.JFK] | 0.665 | 0.651 to 0.679 |
| C(origin)[T.LGA] | 0.699 | 0.684 to 0.714 |
| sched_hour | 1.146 | 1.143 to 1.148 |
| rain | 1.913 | 1.846 to 1.983 |
| visib | 0.923 | 0.919 to 0.928 |
| wind_speed | 1.022 | 1.021 to 1.024 |

Pseudo R-squared: 0.075

![Delay by hour](delay_by_hour.png)

## Limitations

Observational data from one year and three airports: these are associations, not causes.
Flights on the same day are not independent, so the intervals are probably too narrow.
The low pseudo R-squared means most delay variation is not explained by these variables.
