CREATE TABLE bike.events (
  event_id BIGINT, ts TIMESTAMP, kind STRING, payload VARIANT)
USING iceberg
TBLPROPERTIES ('format-version' = '3',
  'write.delete.mode' = 'merge-on-read',
  'write.update.mode' = 'merge-on-read')
;
INSERT INTO bike.events
SELECT id,
  timestamp'2026-11-12 08:00:00' + make_interval(0, 0, 0, 0, 0, id, 0),
  CASE WHEN id % 3 = 0 THEN 'dock_fault' ELSE 'battery' END,
  parse_json(CASE WHEN id % 3 = 0
    THEN concat('{"station": ', id % 120 + 1, ', "code": "E', id % 7, '"}')
    ELSE concat('{"bike": ', 1000 + id,
                ', "battery_pct": ', id % 100, '}') END)
FROM range(300)
;
SELECT kind, count(*) AS events,
  avg(variant_get(payload, '$.battery_pct', 'int')) AS avg_battery
FROM bike.events GROUP BY kind
