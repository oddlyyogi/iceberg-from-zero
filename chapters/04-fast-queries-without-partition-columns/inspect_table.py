import duckdb

from lake import catalog

trips = catalog().load_table("bike.trips")


def show(title, tbl, cols):
    print(title)
    duckdb.sql(f"SELECT {cols} FROM tbl").show(max_width=120)

snaps = trips.inspect.snapshots()
cols = "committed_at, parent_id IS NULL AS first, operation"
show("snapshots", snaps, cols)
mans = trips.inspect.manifests()
cols = "parse_filename(path) AS manifest, added_data_files_count"
show("manifests", mans, cols)
files = trips.inspect.files()
cols = "parse_filename(file_path) AS file, record_count, file_size_in_bytes"
show("files", files, cols)
entries = trips.inspect.entries()
show("entries", entries, "status, sequence_number")
hist = trips.inspect.history()
show("history", hist, "made_current_at, is_current_ancestor")
log = trips.inspect.metadata_log_entries()
show("metadata log", log, "timestamp, parse_filename(file) AS file")
refs = trips.inspect.refs()
show("refs", refs, "name, type")
