import duckdb

con = duckdb.connect("data/bike.duckdb", read_only=True)
con.sql("COPY main.dim_stations TO 'data/stations.csv' (HEADER)")
con.close()

print("Done")
