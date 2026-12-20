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

    con.sql(""" 
        CREATE TABLE IF NOT EXISTS lap_rejects (
        session_key INTEGER, 
        driver_number INTEGER,
        lap_number INTEGER,
        reason TEXT,
        PRIMARY KEY (session_key, driver_number,lap_number)
        )
    """)


def save_session(con, session_key: int) -> None:
    driver_df = get("drivers", session_key=session_key)
    con.sql(""" 
        INSERT OR REPLACE INTO drivers
        SELECT session_key, driver_number, full_name, team_name FROM driver_df
    """)

    lap_df = get("laps", session_key=session_key)
    load_laps(con, lap_df)

    source_count = len(lap_df)
    loaded_count = count_laps(con, session_key=session_key)
    rejected_count = count_rejects(con, session_key=session_key)
    print(session_key, "source:", source_count, "Loaded:", loaded_count,
          "rejected:", rejected_count, "OK" if source_count == loaded_count + rejected_count else "MISMATCH")


def load_laps(con, lap_df) -> None:
    good_laps = lap_df[lap_df["lap_duration"].notna()]
    bad_laps = lap_df[lap_df["lap_duration"].isna()]

    con.sql(""" 
        INSERT OR REPLACE INTO laps
        SELECT session_key, driver_number, lap_number, lap_duration, st_speed FROM good_laps
    """)

    con.sql(""" 
        INSERT OR REPLACE into lap_rejects
        SELECT session_key, driver_number, lap_number, 'missing lap_duration'
        FROM bad_laps
    """)


def count_rejects(con, session_key: int) -> int:
    return con.execute(
        "SELECT COUNT(*) FROM lap_rejects WHERE session_key=?", [session_key]).fetchone()[0]


def count_laps(con, session_key: int) -> int:
    return con.execute(
        "SELECT COUNT(*) FROM laps WHERE session_key = ?", [session_key]).fetchone()[0]


def count_missing_lap_times(con, session_key) -> int:
    return con.execute(
        "SELECT COUNT(*) FROM laps WHERE session_key = ? AND lap_duration IS NUll", [session_key]).fetchone()[0]
