import duckdb
from f1_analytics.openf1 import get

DB_PATH = "data/f1.duckdb"


def connect(path: str = DB_PATH) -> duckdb.DuckDBPyConnection:
    return duckdb.connect(path)


def create_tables(con) -> None:
    con.sql("""
        CREATE TABLE IF NOT EXISTS drivers (
            session_key INTEGER,
            number      INTEGER,
            name        TEXT,
            team        TEXT,
            PRIMARY KEY (session_key, number)
        )
    """)
    con.sql("""
        CREATE TABLE IF NOT EXISTS laps (
            session_key   INTEGER,
            driver_number INTEGER,
            lap_number    INTEGER,
            lap_duration  DOUBLE,
            st_speed      DOUBLE,
            PRIMARY KEY (session_key, driver_number, lap_number)
        )
    """)


def save_session(con, session_key: int) -> None:
    driver_df = get("drivers", session_key=session_key)
    con.sql(""" 
        INSERT OR REPLACE INTO drivers
        SELECT session_key, driver_number, full_name, team_name FROM driver_df
    """)
    laps_df = get("laps", session_key=session_key)
    con.sql(""" 
        INSERT OR REPLACE INTO laps
        SELECT session_key, driver_number,lap_number,lap_duration, st_speed FROM laps_df   
    """)
