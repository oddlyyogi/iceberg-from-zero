CREATE OR REPLACE TABLE bike.monthly_2025 USING iceberg AS
SELECT month(started_at) AS month, count(*) AS trips,
       sum(fare) AS revenue
FROM bike.trips_2025 GROUP BY month(started_at)
;
CREATE OR REPLACE TABLE bike.monthly_2025 USING iceberg AS
SELECT month(started_at) AS month, count(*) AS trips,
       sum(fare) AS revenue,
       round(avg(duration_s) / 60, 1) AS avg_minutes
FROM bike.trips_2025 GROUP BY month(started_at)
