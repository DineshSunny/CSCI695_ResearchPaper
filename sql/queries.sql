-- Q1: Pickup location filter
SELECT COUNT(*)
FROM trips
WHERE pickup_zone_id = 132;

-- Q2: One-hour date range
SELECT COUNT(*)
FROM trips
WHERE pickup_time >= '2025-01-15 12:00:00'
  AND pickup_time <  '2025-01-15 13:00:00';

-- Q3: Location and date range
SELECT COUNT(*), SUM(total_amount)
FROM trips
WHERE pickup_zone_id = 132
  AND pickup_time >= '2025-01-15'
  AND pickup_time <  '2025-01-16';

-- Q4: Join with zone information
SELECT z.zone, COUNT(*), SUM(t.total_amount)
FROM trips t
JOIN taxi_zones z ON z.location_id = t.pickup_zone_id
WHERE z.location_id = 132
GROUP BY z.zone;

-- Q5: Latest 100 trips from a location
SELECT trip_id, pickup_time, total_amount
FROM trips
WHERE pickup_zone_id = 132
ORDER BY pickup_time DESC, trip_id DESC
LIMIT 100;