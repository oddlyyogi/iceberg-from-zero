CREATE TABLE IF NOT EXISTS bike.fare_fixes_2025 USING iceberg AS
SELECT trip_id, fare + 1.00 AS fare
FROM bike.trips_2025
WHERE trip_id % 100000 = 0
;
MERGE INTO bike.trips_2025 t
USING bike.fare_fixes_2025 f
ON t.trip_id = f.trip_id
WHEN MATCHED AND t.fare <> f.fare THEN
  UPDATE SET t.fare = f.fare
