from f1_analytics.models import Track

tracks = [
    Track(name="Albert Park", country="Australia",
          length_km=5.278, laps=58, corners=14),
    Track(name="Shanghai International Circuit",
          country="China", length_km=5.451, laps=56, corners=16),
    Track(name="Suzuka", country="Japan",
          length_km=5.807, laps=53, corners=18),
    Track(name="Miami International Autodrome", country="USA",
          length_km=5.412, laps=57, corners=19),
    Track(name="Circuit Gilles-Villeneuve", country="Canada",
          length_km=4.361, laps=70, corners=14),
    Track(name="Circuit de Monaco", country="Monaco",
          length_km=3.337, laps=78, corners=19),
    Track(name="Circuit de Barcelona-Catalunya",
          country="Spain", length_km=4.657, laps=66, corners=14),
    Track(name="Red Bull Ring", country="Austria",
          length_km=4.318, laps=71, corners=10),
    Track(name="Silverstone", country="United Kingdom",
          length_km=5.891, laps=52, corners=18),
    Track(name="Spa-Francorchamps", country="Belgium",
          length_km=7.004, laps=44, corners=19),
    Track(name="Hungaroring", country="Hungary",
          length_km=4.381, laps=70, corners=14),
    Track(name="Zandvoort", country="Netherlands",
          length_km=4.259, laps=72, corners=14),
    Track(name="Monza", country="Italy",
          length_km=5.793, laps=53, corners=11),
    Track(name="Madring", country="Spain",
          length_km=5.474, laps=57, corners=22),
    Track(name="Baku City Circuit", country="Azerbaijan",
          length_km=6.003, laps=51, corners=20),
    Track(name="Sepang International Circuit", country="Malaysia",
          length_km=5.543, laps=56, corners=15),
    Track(name="Marina Bay Street Circuit", country="Singapore",
          length_km=4.940, laps=62, corners=19),
    Track(name="Circuit of the Americas", country="USA",
          length_km=5.513, laps=56, corners=20),
    Track(name="Autódromo Hermanos Rodríguez", country="Mexico",
          length_km=4.304, laps=71, corners=17),
    Track(name="Interlagos", country="Brazil",
          length_km=4.309, laps=71, corners=15),
    Track(name="Las Vegas Strip Circuit", country="USA",
          length_km=6.201, laps=50, corners=17),
    Track(name="Lusail International Circuit", country="Qatar",
          length_km=5.419, laps=57, corners=16),
    Track(name="Yas Marina Circuit", country="UAE",
          length_km=5.281, laps=58, corners=16),
]


def get_track(name: str) -> Track | None:
    for t in tracks:
        if t.name == name:
            return t
    return None
