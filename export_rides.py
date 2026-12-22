import duckdb

con = duckdb.connect("data/bike.duckdb", read_only=True)
con.sql("""
    COPY (
        SELECT
            ride_id,
            rideable_type,
            rider_type,
            started_at,
            ended_at,
            start_station_id,
            end_station_id
        FROM main.stg_rides
    ) TO 'data/rides.csv' (HEADER)
""")
con.close()

print("Done")
