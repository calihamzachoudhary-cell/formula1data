import duckdb
from f1_analytics.openf1 import get
con = duckdb.connect(
    "/Users/tashfeenamin/Documents/formula1data/data/f1.duckdb")
con.sql("""
    CREATE TABLE IF NOT EXISTS drivers(
    number INTEGER PRIMARY KEY,
    name TEXT,
    team TEXT
    )
""")

df = get("drivers", session_key=9912)
con.sql("""INSERT OR REPLACE INTO drivers 
SELECT driver_number, full_name, team_name from df
""")
print(con.sql("SELECT * FROM  drivers ORDER BY number"))
