"""Run the SQL reports, statistical tests and a logistic regression."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

from db import engine

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"


def compare(df, mask):
    """Delay rates of two groups, difference with 95% CI and chi-square p."""
    a, b = df.loc[mask, "delayed"], df.loc[~mask, "delayed"]
    diff = a.mean() - b.mean()
    se = np.sqrt(a.mean() * (1 - a.mean()) / len(a) + b.mean() * (1 - b.mean()) / len(b))
    p = stats.chi2_contingency(pd.crosstab(mask, df.delayed)).pvalue
    return (f"{100 * a.mean():.1f}% vs {100 * b.mean():.1f}% "
            f"(difference {100 * diff:.1f} points, 95% CI {100 * (diff - 1.96 * se):.1f} to "
            f"{100 * (diff + 1.96 * se):.1f}, p {'< 0.001' if p < 0.001 else f'= {p:.3f}'}, "
            f"n = {len(a):,} and {len(b):,})")


def main():
    REPORTS.mkdir(exist_ok=True)
    con = engine()
    for q in sorted((ROOT / "sql").glob("0[2-9]*.sql")):
        pd.read_sql(q.read_text(), con).to_csv(REPORTS / f"{q.stem}.csv", index=False)
    df = pd.read_sql("SELECT * FROM fact_flights", con)
    con.dispose()

    flown = df.dropna(subset=["delayed", "precip", "visib", "wind_speed"]).copy()
    flown["delayed"] = flown.delayed.astype(int)
    flown["rain"] = (flown.precip > 0).astype(int)
    model = smf.logit("delayed ~ sched_hour + rain + visib + wind_speed + C(origin)",
                      data=flown).fit(disp=False)
    odds = np.exp(pd.concat([model.params, model.conf_int()], axis=1))
    odds.columns = ["odds_ratio", "ci_low", "ci_high"]
    odds.drop("Intercept").round(3).to_csv(REPORTS / "logit_odds_ratios.csv")

    by_hour = pd.read_csv(REPORTS / "03_hour_of_day.csv")
    by_hour.plot(x="sched_hour", y="delayed_pct", marker="o", legend=False, figsize=(8, 4),
                 title="Flights delayed more than 15 minutes (%)")
    plt.xlabel("Scheduled departure hour")
    plt.tight_layout()
    plt.savefig(REPORTS / "delay_by_hour.png", dpi=120)

    lines = [
        "# Findings: NYC departures, 2013", "",
        f"- Flights in the data: {len(df):,}; cancelled: {int(df.cancelled.sum()):,}",
        f"- Delayed more than 15 minutes (flown flights): {100 * df.delayed.mean():.1f}%",
        f"- Evening (17:00 or later) vs earlier: {compare(flown, flown.sched_hour >= 17)}",
        f"- Rain in the departure hour vs dry: {compare(flown, flown.rain == 1)}", "",
        "## Logistic regression (odds of delay)", "",
        "| Term | Odds ratio | 95% CI |", "|---|---|---|",
        *[f"| {i} | {r.odds_ratio:.3f} | {r.ci_low:.3f} to {r.ci_high:.3f} |"
          for i, r in odds.drop("Intercept").iterrows()],
        "", f"Pseudo R-squared: {model.prsquared:.3f}", "",
        "![Delay by hour](delay_by_hour.png)", "",
        "## Limitations", "",
        "Observational data from one year and three airports: these are associations, not causes.",
        "Flights on the same day are not independent, so the intervals are probably too narrow.",
        "The low pseudo R-squared means most delay variation is not explained by these variables.",
    ]
    (REPORTS / "findings.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
