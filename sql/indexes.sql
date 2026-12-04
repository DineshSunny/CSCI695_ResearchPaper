CREATE INDEX idx_trips_pickup_zone
ON trips (pickup_zone_id);

CREATE INDEX idx_trips_pickup_time
ON trips (pickup_time);

CREATE INDEX idx_trips_zone_time_id
ON trips (pickup_zone_id, pickup_time DESC, trip_id DESC);