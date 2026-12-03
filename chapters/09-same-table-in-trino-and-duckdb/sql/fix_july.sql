SET spark.sql.sources.partitionOverwriteMode = dynamic
;
INSERT OVERWRITE bike.trips_2025
SELECT trip_id, bike_id, rider_id, start_station, end_station, started_at,
       ended_at, duration_s, distance_m,
       CASE WHEN fare_usd > 0 THEN fare_usd + 0.10 ELSE fare_usd END,
       member, bike_type
FROM bike.trips_2025
WHERE started_at >= '2025-07-01' AND started_at < '2025-08-01'
