DROP SCHEMA IF EXISTS bike CASCADE;

CREATE SCHEMA bike;

CREATE TABLE
    bike.stations (
        station_id text PRIMARY KEY,
        station_name text NOT NULL UNIQUE,
        latitude numeric(9, 6) NOT NULL CHECK (latitude BETWEEN 40 AND 41.5),
        longitude numeric(9, 6) NOT NULL CHECK (longitude BETWEEN -75 AND -73)
    );

CREATE TABLE
    bike.weather_hours (
        weather_hour timestamp PRIMARY KEY,
        temperature_c numeric(4, 1) NOT NULL,
        precipitation_mm numeric(5, 1) NOT NULL CHECK (precipitation_mm >= 0),
        snowfall_cm numeric(5, 2) NOT NULL CHECK (snowfall_cm >= 0),
        wind_speed_kmh numeric(5, 1) NOT NULL CHECK (wind_speed_kmh >= 0)
    );

CREATE TABLE
    bike.rides (
        ride_id text PRIMARY KEY,
        rideable_type text NOT NULL CHECK (
            rideable_type IN ('classic_bike', 'electric_bike')
        ),
        rider_type text NOT NULL CHECK (rider_type IN ('member', 'casual')),
        started_at timestamp NOT NULL,
        ended_at timestamp NOT NULL,
        start_station_id text NOT NULL REFERENCES bike.stations (station_id),
        end_station_id text REFERENCES bike.stations (station_id),
        CONSTRAINT rides_end_after_start CHECK (ended_at >= started_at)
    );