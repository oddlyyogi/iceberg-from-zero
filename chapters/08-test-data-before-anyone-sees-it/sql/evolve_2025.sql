ALTER TABLE bike.trips_2025
  ADD COLUMN raining BOOLEAN COMMENT 'rain at start'
;
ALTER TABLE bike.trips_2025 RENAME COLUMN fare_usd TO fare
;
ALTER TABLE bike.trips_2025 ALTER COLUMN bike_id TYPE BIGINT
;
ALTER TABLE bike.trips_2025 ADD PARTITION FIELD day(started_at)
;
ALTER TABLE bike.trips_2025 WRITE ORDERED BY start_station, started_at
;
ALTER TABLE bike.trips_2025 SET TBLPROPERTIES ('source' = 'backfill-2025')
