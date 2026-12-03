CALL lake.system.rewrite_data_files(
  table => 'bike.trips_2025',
  strategy => 'sort',
  where => 'started_at >= "2025-07-01" AND started_at < "2025-08-01"',
  options => map('rewrite-all', 'true'))
;
CALL lake.system.rewrite_data_files(
  table => 'bike.trips_2025',
  strategy => 'sort',
  sort_order => 'zorder(start_station, started_at)',
  where => 'started_at >= "2025-08-01" AND started_at < "2025-09-01"',
  options => map('rewrite-all', 'true'))
