{{ config(materialized='incremental', unique_key='ride_id') }}
SELECT rides.ride_id,
       rides.rideable_type,
       rides.rider_type,
       rides.started_at,
       rides.ended_at,
       rides.start_station_id,
       rides.end_station_id,
       weather.temperature_2m,
       weather.precipitation,
       weather.snowfall,
       weather.wind_speed_10m,
       {{ minutes_between('rides.started_at', 'rides.ended_at') }} AS duration_minutes
FROM {{ ref('stg_rides') }} AS rides
LEFT JOIN {{ ref('stg_weather') }} AS weather
 ON date_trunc('hour', rides.started_at) = weather.weather_hour
 {% if is_incremental() %}
WHERE rides.started_at >= (SELECT max(started_at) - INTERVAL 1 DAY FROM {{ this }})
{% endif %}