{% set measures = ['temperature_2m', 'precipitation', 'snowfall', 'wind_speed_10m'] %}

SELECT
{% for measure in measures %}
    min({{ measure }}) AS min_{{ measure }},
    max({{ measure }}) AS max_{{ measure }},
    avg({{ measure }}) AS avg_{{ measure }}{% if not loop.last %},{% endif %}
{% endfor %}
FROM {{ ref('stg_weather') }}
WHERE weather_hour >= '{{ var("analysis_start") }}'