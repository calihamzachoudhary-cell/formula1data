import time
import requests
import pandas as pd
from f1_analytics.models import Driver, Team

BASE = "https://api.openf1.org/v1"


def get(endpoint: str, **params) -> pd.DataFrame:
    response = requests.get(f"{BASE}/{endpoint}", params=params, timeout=30)
    response.raise_for_status()
    time.sleep(2.5)
    return pd.DataFrame(response.json())


def fetch_drivers(session_key: int) -> list[Driver]:
    df = get("drivers", session_key=session_key)
    drivers = []
    for row in df.itertuples():
        driver = Driver(row.driver_number, row.full_name,
                        row.team_name, row.country_code)
        drivers.append(driver)
    return drivers


def teams_from_drivers(drivers: list[Driver]) -> list[Team]:
    teams = {}
    for driver in drivers:
        if driver.team_name not in teams:
            teams[driver.team_name] = Team(driver.team_name, "", [])
        teams[driver.team_name].drivers.append(driver)
    return list(teams.values())


def teams_from_drivers(drivers: list[Driver]) -> list[Team]:
    teams = {}
    for driver in drivers:
        team = driver.team_name
        if not team:
            team = "Unknown"
        if team not in teams:
            teams[team] = Team(name=team, colour="", drivers=[])
        teams[team].drivers.append(driver)
    return list(teams.keys())
