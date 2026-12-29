"""Create the database, load the real data and create the views."""
import importlib.util
import re
from pathlib import Path

import pandas as pd
from sqlalchemy import String, text

from db import DATABASE, engine

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(importlib.util.find_spec("nycflights13").origin).parent / "data"
TEXT_COLUMNS = {"carrier": String(2), "origin": String(3), "dest": String(3),
                "faa": String(3), "tailnum": String(10), "time_hour": String(30),
                "name": String(100), "tzone": String(50), "dst": String(1)}


def main():
    master = engine("master", isolation_level="AUTOCOMMIT")
    with master.connect() as con:
        con.execute(text(f"IF DB_ID('{DATABASE}') IS NULL CREATE DATABASE {DATABASE};"))

    target = engine(fast_executemany=True)
    files = {"flights": "flights.csv.zip", "airlines": "airlines.csv",
             "airports": "airports.csv", "weather": "weather.csv"}
    for table, file in files.items():
        df = pd.read_csv(SOURCE / file)
        types = {c: t for c, t in TEXT_COLUMNS.items() if c in df.columns}
        df.to_sql(table, target, if_exists="replace", index=False,
                  dtype=types, chunksize=10_000)
        print(f"{table}: {len(df):,} rows")

    script = (ROOT / "sql" / "01_model.sql").read_text()
    with target.begin() as con:
        for batch in re.split(r"(?im)^\s*GO\s*$", script):
            if batch.strip() and not batch.strip().upper().startswith("USE "):
                con.execute(text(batch))
    print("Views created")


if __name__ == "__main__":
    main()
