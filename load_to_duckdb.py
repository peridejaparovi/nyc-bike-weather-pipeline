from pathlib import Path

import duckdb

con = duckdb.connect("data/bike.duckdb")
con.sql("CREATE SCHEMA IF NOT EXISTS raw")

csv_types = "{'ride_id': 'VARCHAR', 'start_station_id': 'VARCHAR', 'end_station_id': 'VARCHAR'}"

for csv_path in sorted(Path("data/raw/rides").glob("*.csv")):
    con.sql(f"""
        CREATE TABLE IF NOT EXISTS raw.rides AS
        SELECT * FROM read_csv('{csv_path}', types={csv_types}) LIMIT 0
    """)
    before = con.sql("SELECT count(*) FROM raw.rides").fetchall()[0][0]
    con.sql(f"""
        INSERT INTO raw.rides BY NAME
        SELECT * FROM read_csv('{csv_path}', types={csv_types})
        WHERE ride_id NOT IN (SELECT ride_id FROM raw.rides)
    """)
    after = con.sql("SELECT count(*) FROM raw.rides").fetchall()[0][0]
    print(f"{csv_path.name}: added {after - before} rides")

con.sql("SELECT count(*) AS rides FROM raw.rides").show()

con.sql("""
    CREATE OR REPLACE TABLE raw.weather AS
    SELECT
        unnest(hourly.time) AS weather_time,
        unnest(hourly.temperature_2m) AS temperature_2m,
        unnest(hourly.precipitation) AS precipitation,
        unnest(hourly.snowfall) AS snowfall,
        unnest(hourly.wind_speed_10m) AS wind_speed_10m
    FROM read_json('data/raw/weather.json')
""")
con.sql("SELECT count(*) AS hours FROM raw.weather").show()

con.close()
