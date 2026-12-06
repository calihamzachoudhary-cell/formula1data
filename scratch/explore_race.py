import time
import requests
import pandas as pd

BASE = "https://api.openf1.org/v1"


def get(endpoint: str, **params) -> pd.DataFrame:
    respone = requests.get(f"{BASE}/{endpoint}", params=params, timeout=30)
    respone.raise_for_status()
    time.sleep(2.5)
    return pd.DataFrame(respone.json())


races = get("sessions", year=2025, session_name="Race")
print(races[["session_key", "circuit_short_name", "country_name", "date_start"]])

# show every column, don't hide any with "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
all_rows = []
for race in races.itertuples():
    drivers = get("drivers", session_key=race.session_key)
    results = get("session_result", session_key=race.session_key)
    table = drivers.merge(
        results, on=["driver_number", "session_key"], how="left")
    table["race"] = race.circuit_short_name
    all_rows.append(table)

    print(f"\n=== {race.circuit_short_name} ({race.date_start[:10]}) ===")
    print(table[["position", "full_name", "team_name", "driver_number"]]
          .sort_values("position").to_string(index=False))
    break

# 3. one big table for the whole season, saved for later
season = pd.concat(all_rows, ignore_index=True)
season.to_csv("season_2025.csv", index=False)
print(f"\nSaved {len(season)} rows to season_2025.csv")
