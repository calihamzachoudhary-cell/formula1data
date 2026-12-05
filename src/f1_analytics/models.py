from dataclasses import dataclass


@dataclass
class Track:
    name: str
    country: str
    length_km: float
    laps: int
    corners: int

    @property
    def race_distance_km(self) -> float:
        return float(self.length_km * self.laps)


max_v = Track(name="Bahrian", country="Bahrain",
              length_km=112233, laps=45, corners=44)
print(max_v.race_distance_km)
