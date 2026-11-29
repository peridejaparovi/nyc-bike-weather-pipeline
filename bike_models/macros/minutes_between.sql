{% macro minutes_between(start_column, end_column) %}
    date_diff('second', {{ start_column }}, {{ end_column }}) / 60.0
{% endmacro %}