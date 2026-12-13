from f1_analytics.storage import connect, create_tables, save_session

con = connect()
create_tables(con)
save_session(con, 9912)
save_session(con, 9947)
print(con.sql("SELECT session_key, count(*) as laps from laps GROUP by session_key"))
