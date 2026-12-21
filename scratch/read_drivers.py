import duckdb
con = duckdb.connect("data/f1.duckdb")

print(con.sql("SHOW TABLES"))
# print(con.sql("SELECT * FROM  laps"))
# print(con.sql("SELECT * FROM  drivers"))

con = duckdb.connect("data/f1.duckdb")
con.sql("DELETE FROM laps WHERE lap_duration IS NULL")
print("laps left with no time:", con.execute(
    "SELECT COUNT(*) FROM laps WHERE lap_duration IS NULL").fetchone()[0])

print(con.execute("""
    SELECT d.name, l.driver_number, l.lap_number
    FROM laps l
    JOIN drivers d
      ON l.driver_number = d.number
     AND l.session_key = d.session_key
    WHERE l.session_key = ?
      AND l.lap_duration IS NULL
""", [9912]).df())

print(con.execute("SELECT count(*) FROM lap_rejects").df())
