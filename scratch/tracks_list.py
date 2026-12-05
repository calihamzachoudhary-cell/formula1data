# A list of tracks. Each track is a dictionary with the SAME keys.
tracks = [
    {"name": "Monza", "country": "Italy",
        "length_km": 5.793, "laps": 53, "corners": 11},
    {"name": "Silverstone", "country": "UK",
        "length_km": 5.891, "laps": 52, "corners": 18},
    {"name": "Monaco", "country": "Monaco",
        "length_km": 3.337, "laps": 78, "corners": 19},
    {"name": "Spa-Francorchamps", "country": "Belgium",
        "length_km": 7.004, "laps": 44, "corners": 20},
    {"name": "Lusail", "country": "Qatar",
        "length_km": 5.419, "laps": 57, "corners": 16},
]

# Loop 1: print every track with its race distance
print("All tracks:")
for track in tracks:
    race_distance = track["length_km"] * track["laps"]
    print(
        f"{track['name']} ({track['country']}): "
        f"{track['laps']} laps x {track['length_km']} km = {race_distance:.1f} km, "
        f"{track['corners']} corners"
    )

# Loop 2: print only the tracks longer than 5.5 km
print()
print("Tracks longer than 5.5 km:")
for track in tracks:
    if track["length_km"] > 5.5:
        print(track["name"])

print("Tracks with more corner")
# check = 0
# corner_track = ''

# for corn in tracks:
#     if corn['corners'] > check:
#         check = corn['corners']
#         corner_track = corn["name"]
# print(f"The Track with most corners is {corner_track}")

most = max(tracks, key=lambda track: track["corners"])
print(most["name"])
