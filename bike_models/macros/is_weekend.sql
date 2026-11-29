{% macro is_weekend(date_column) %}
    dayofweek({{ date_column }}) IN (0, 6)
{% endmacro %}