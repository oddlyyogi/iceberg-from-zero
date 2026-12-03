#!/bin/sh
docker compose exec -T trino trino --catalog lake --schema bike \
  --output-format ALIGNED --execute "$1"
