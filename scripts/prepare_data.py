from pathlib import Path
import pandas as pd

columns = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
    "PULocationID",
    "DOLocationID",
    "trip_distance",
    "fare_amount",
    "total_amount",
    "payment_type",
]

trips = pd.read_parquet(
    "data/yellow_tripdata_2025-01.parquet",
    columns=columns,
)

trips.columns = [
    "pickup_time", "dropoff_time",
    "pickup_zone_id", "dropoff_zone_id",
    "trip_distance", "fare_amount",
    "total_amount", "payment_type",
]

trips.to_csv("data/trips.csv", index=False)

print("Trip records:", len(trips))
print("CSV size (MB):",
      round(Path("data/trips.csv").stat().st_size / 1_000_000, 2))
print("Missing values per column:")
print(trips.isna().sum())