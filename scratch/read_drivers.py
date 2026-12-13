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

print(con.sql("""
    SELECT s.date_start, s.circuit_short_name, d.name, d.team
    FROM drivers d
    JOIN sessions s ON d.session_key = s.session_key
    WHERE d.number = 22
    ORDER BY s.date_start
"""))
