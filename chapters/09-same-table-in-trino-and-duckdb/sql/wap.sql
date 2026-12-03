ALTER TABLE bike.trips_2025 SET TBLPROPERTIES ('write.wap.enabled' = 'true')
;
ALTER TABLE bike.trips_2025 CREATE BRANCH audit
  RETAIN 7 DAYS WITH SNAPSHOT RETENTION 2 SNAPSHOTS
;
SET spark.wap.branch = audit
;
INSERT INTO bike.trips_2025
SELECT 31000000 + id, 1001, 1, 17, 18,
       timestamp'2025-12-31 22:00:00' + make_interval(0, 0, 0, 0, 0, 0, id),
       timestamp'2025-12-31 22:20:00' + make_interval(0, 0, 0, 0, 0, 0, id),
       1200, 4000.0, 4.40, false, 'classic', false
FROM range(100)
;
SELECT 'main' AS ref, count(*) AS late
FROM bike.trips_2025 VERSION AS OF 'main'
WHERE trip_id >= 31000000
UNION ALL
SELECT 'audit', count(*)
FROM bike.trips_2025 VERSION AS OF 'audit'
WHERE trip_id >= 31000000
