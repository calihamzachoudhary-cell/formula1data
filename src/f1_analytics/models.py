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


@dataclass
class Driver:
    number: int
    full_name: str
    team_name: str
    country_code: str | None


@dataclass
class Team:
    name: str
    colour: str
    drivers: list[Driver]

    @property
    def driver_names(self) -> list[str]:
        names = []
        for driver in self.drivers:
            names.append(driver.full_name)
        return names


# max_v = Track(name="Bahrian", country="Bahrain",
#               length_km=112233, laps=45, corners=44)
# print(max_v.race_distance_km)
