"""Connection to a local SQL Server using Windows authentication."""
import os
from urllib.parse import quote_plus

import pyodbc
from sqlalchemy import create_engine

SERVER = os.getenv("SQLSERVER", "localhost")  # e.g. localhost\SQLEXPRESS
DATABASE = "FlightDelays"


def engine(database=DATABASE, **kwargs):
    installed = pyodbc.drivers()
    for driver in ("ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server"):
        if driver in installed:
            break
    else:
        raise SystemExit("Install Microsoft ODBC Driver 18 for SQL Server.")
    # TrustServerCertificate is for this local server only.
    text = (f"DRIVER={{{driver}}};SERVER={SERVER};DATABASE={database};"
            "Trusted_Connection=yes;TrustServerCertificate=yes")
    return create_engine("mssql+pyodbc:///?odbc_connect=" + quote_plus(text), **kwargs)
