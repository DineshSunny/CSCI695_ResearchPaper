CREATE TABLE taxi_zones (
    location_id INTEGER PRIMARY KEY,
    borough TEXT,
    zone TEXT,
    service_zone TEXT
);

CREATE TABLE trips (
    trip_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    pickup_time TIMESTAMP,
    dropoff_time TIMESTAMP,
    pickup_zone_id INTEGER,
    dropoff_zone_id INTEGER,
    trip_distance DOUBLE PRECISION,
    fare_amount DOUBLE PRECISION,
    total_amount DOUBLE PRECISION,
    payment_type INTEGER
);