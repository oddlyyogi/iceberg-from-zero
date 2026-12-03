CREATE TABLE bike.trips_2025
USING iceberg
PARTITIONED BY (month(started_at), bucket(8, start_station))
TBLPROPERTIES ('format-version' = '2')
AS
WITH base AS (
  SELECT 20000000 + id AS trip_id, id FROM range(5000000)
),
timed AS (
  SELECT *, timestamp_seconds(1735689600 + (id % 365) * 86400
           + CAST(rand(1) * 86400 AS BIGINT)) AS started_at,
         CAST(60 + exp(6.6 + randn(2) * 0.6) AS INT) AS duration_s,
         rand(3) < 0.7 AS member, rand(4) < 0.35 AS electric
  FROM base
)
SELECT trip_id,
       CAST(1000 + rand(5) * 4000 AS INT) AS bike_id,
       CAST(1 + rand(6) * 20000 AS BIGINT) AS rider_id,
       CAST(1 + rand(7) * 120 AS INT) AS start_station,
       CAST(1 + rand(8) * 120 AS INT) AS end_station,
       started_at,
       started_at + make_interval(0, 0, 0, 0, 0, 0, duration_s) AS ended_at,
       duration_s,
       CAST(duration_s * (2.2 + rand(9) * 2.6) AS DOUBLE) AS distance_m,
       CAST(CASE WHEN member AND duration_s <= 2700 THEN 0
            ELSE 1 + duration_s / 60.0
                 * (CASE WHEN electric THEN 0.26 ELSE 0.17 END)
       END AS DECIMAL(8, 2)) AS fare_usd,
       member,
       CASE WHEN electric THEN 'electric' ELSE 'classic' END AS bike_type
FROM timed
