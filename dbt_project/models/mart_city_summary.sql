WITH traffic_summary AS (
    SELECT
        date,
        day_of_week,
        COUNT(*) AS total_intervals,
        SUM(total) AS total_vehicles,
        ROUND(AVG(total), 2) AS avg_vehicles,
        MAX(total) AS peak_vehicles
    FROM public.traffic_data
    GROUP BY date, day_of_week
)

SELECT * FROM traffic_summary
ORDER BY date
