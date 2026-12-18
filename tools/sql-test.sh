#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
test ! -e .sql-lab
for i in 84 85 86 87 90; do
 native/sql start "$i"
 if native/sql verify; then exit 1; fi
 case $i in
 84) echo 12 > .sql-lab/pool;;
 85) native/sql query 'create index customer on orders(customer_id)';;
 86) native/sql query analyze;;
 87) echo $(( $(cat .sql-lab/max_pages) + 50 )) > .sql-lab/max_pages;;
 90) python3 - <<'PY'
import sqlite3
with sqlite3.connect('.sql-lab/app.db') as db:
 db.execute("attach database '.sql-lab/backup.db' as old")
 db.execute("insert or ignore into main.orders select * from old.orders")
PY
 ;;
 esac
 native/sql verify
 native/sql reset
 native/sql cleanup
done
