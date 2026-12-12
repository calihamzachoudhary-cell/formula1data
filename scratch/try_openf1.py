from f1_analytics.openf1 import fetch_drivers
from f1_analytics.openf1 import teams_from_drivers

grid = fetch_drivers(9912)
print(len(grid))
print(grid[0])

fetch_f1_drivers = fetch_drivers(9912)
teams_and_driver = teams_from_drivers(fetch_f1_drivers)
for team in teams_and_driver:
    print(team.name, team.drivers)
    print(f"total teams: {len(teams_and_driver)}")
