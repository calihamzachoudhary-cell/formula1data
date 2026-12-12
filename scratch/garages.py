drivers = [("Norris", "McLaren"), ("Max", "Red Bull"),
           ("Leclerc", "Ferrari"), ("Piastri", "McLaren"),
           ("Doohan", None), ("Hamilton", "Ferrari"),
           ("Tsunoda", "Red Bull"), ("Colapinto", "")]

garage = {}
for driver in drivers:
    name = driver[0]
    team = driver[1]
    if not team:
        team = "Unknown"

    if team not in garage:
        garage[team] = []
    garage[team].append(name)
print(garage)
