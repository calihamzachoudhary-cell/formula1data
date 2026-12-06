import time
import requests
import pandas as pd

BASE = "https://api.openf1.org/v1"


def get(endpoint: str, **param) -> pd.DataFrame:
    response = requests.get(f"{BASE}/{endpoint}", params=param, timeout=30)
    response.raise_for_status()
    time.sleep(2.5)
    return pd.DataFrame(response.json())


races = get("sessions", year=2025,
            circuit_short_name="Monza", session_name="Race")
session_key = races.iloc[0]["session_key"]
print(session_key)


laped = get("laps", session_key=session_key)
lap = laped.head()

lap_duration = laped["lap_duration"].min()
print(lap_duration)
max_laps = laped[laped["driver_number"] == 1]

max_fastest = max_laps["lap_duration"].min()
print(max_fastest)

drivers = laped.groupby("driver_number")
fastest = drivers["lap_duration"].min()
fastest = fastest.reset_index()

drivers = get("drivers", session_key=session_key)
their_names = drivers[["driver_number", "full_name", "team_name"]]

result = fastest.merge(their_names, on="driver_number")
result = result.sort_values("lap_duration")
result = result[["full_name", "team_name", "driver_number", "lap_duration"]]
print(result)
