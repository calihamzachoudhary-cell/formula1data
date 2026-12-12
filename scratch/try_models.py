from f1_analytics.models import Driver, Team
norris = Driver(4, "Lando Norris", "Mclaren", "GBR")
piastri = Driver(81, "Oscar Piastri", "Mclaren", "Aurs")

mclaren = Team("Mclaren", "FF8000", [norris, piastri])

print(mclaren.driver_names)
