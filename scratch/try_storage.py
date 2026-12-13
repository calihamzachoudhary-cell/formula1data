from f1_analytics.openf1 import get
from f1_analytics.storage import connect, create_tables, save_session

con = connect()
create_tables(con)

races = get("sessions", year=2025, session_name="Race")

# save the race list too, so we can see circuit names
con.sql("""
    CREATE OR REPLACE TABLE sessions AS
    SELECT session_key, circuit_short_name, date_start FROM races
""")

for session_key in races["session_key"]:
    print(f"Saving {session_key}...")
    save_session(con, session_key)

print(con.sql("SELECT COUNT(*) AS races FROM sessions"))
