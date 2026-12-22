import duckdb

con = duckdb.connect("data/bike.duckdb", read_only=True)
con.sql("COPY main.stg_weather TO 'data/weather.csv' (HEADER)")
con.close()

print("Done")
