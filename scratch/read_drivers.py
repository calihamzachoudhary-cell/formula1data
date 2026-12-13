import duckdb
con = duckdb.connect("data/f1.duckdb")

print(con.sql("SHOW TABLES"))
print(con.sql("SELECT * FROM  laps"))
print(con.sql("SELECT * FROM  drivers"))

print(con.sql("""
 SELECT name, team, MIN(lap_duration) AS fastest_lap FROM laps
 JOIN drivers ON laps.driver_number = drivers.number
 GROUP BY name, team
 ORDER BY fastest_lap
"""))
