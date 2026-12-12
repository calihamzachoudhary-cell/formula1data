import duckdb
con = duckdb.connect("f1.duckdb")
con.sql("DROP TABLE IF EXISTS drivers")
con.sql(""" 
CREATE TABLE IF NOT EXISTS drivers(
    number INTEGER PRIMARY KEY,
    name TEXT,
    team TEXT
)
""")
con.sql("INSERT INTO drivers VALUES (4, 'Lando Norris','Mclaren')")
con.sql("INSERT INTO drivers VALUES (1, 'Max VERSTAPPEN', 'Red Bull Racing')")
print(con.sql("Select * from drivers"))
