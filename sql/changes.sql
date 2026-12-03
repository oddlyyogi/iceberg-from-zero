CALL lake.system.create_changelog_view(
  table => 'bike.trips_2025',
  options => map('start-snapshot-id', '{A}', 'end-snapshot-id', '{B}'),
  identifier_columns => array('trip_id'))
;
SELECT _change_type, count(*) AS rows FROM trips_2025_changes
GROUP BY _change_type;
SELECT trip_id, fare, _change_type FROM trips_2025_changes
