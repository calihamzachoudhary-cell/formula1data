import duckdb
import pandas as pd
from f1_analytics.storage import create_tables, load_laps, count_laps, count_rejects, count_missing_lap_times


def test_count_laps_count_only_one_race():
    con = duckdb.connect(":memory:")
    create_tables(con)
    laps_df = pd.DataFrame({
        "session_key": [1, 1, 2],
        "driver_number": [4, 4, 1],
        "lap_number": [1, 2, 2],
        "lap_duration": [80.9, 81.2, 81.0],
        "st_speed": [320.0, 318.0, 322.0],
    })
    con.sql("INSERT INTO laps SELECT * FROM laps_df")
    assert count_laps(con, 1) == 2


def test_count_missing_lap_times():
    con = duckdb.connect(":memory:")
    create_tables(con)
    laps_df = pd.DataFrame({
        "session_key":   [1, 1, 1, 1, 2],
        "driver_number": [4, 4, 4, 1, 1],
        "lap_number":    [1, 2, 3, 1, 1],
        "lap_duration":  [80.9, None, None, 81.0, None],
        "st_speed":      [320.0, 318.0, 319.0, 322.0, 321.0],
    })
    con.sql("INSERT INTO laps SELECT * FROM laps_df")
    assert count_missing_lap_times(con, 1) == 2


def test_load_laps_sends_bad_laps_to_rejects():
    con = duckdb.connect(":memory:")
    create_tables(con)
    lap_df = pd.DataFrame({
        "session_key": [1, 1, 1],
        "driver_number": [4, 4, 27],
        "lap_number": [1, 2, 2],
        "lap_duration": [80.9, 81.2, None],
        "st_speed": [320.0, 318.0, None]
    })
    load_laps(con, lap_df)
    assert count_laps(con, 1) == 2
    assert count_rejects(con, 1) == 1   # how many have None?
    assert len(lap_df) == count_laps(con, 1) + count_rejects(con, 1)


def test_rejected_lap_has_a_reason():
    con = duckdb.connect(":memory:")
    create_tables(con)
    lap_df = pd.DataFrame({
        "session_key":   [1],
        "driver_number": [27],
        "lap_number":    [1],
        "lap_duration":  [None],     # one bad lap only
        "st_speed":      [None],
    })
    load_laps(con, lap_df)
    reason = con.execute("SELECT reason from lap_rejects").fetchone()[0]
    assert reason == "missing lap_duration"
