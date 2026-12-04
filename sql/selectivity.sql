SELECT
    COUNT(*) AS total_trips,
    COUNT(*) FILTER (
        WHERE pickup_zone_id = 132
    ) AS zone_132_trips,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE pickup_zone_id = 132
        ) / COUNT(*), 2
    ) AS matching_percent
FROM trips;