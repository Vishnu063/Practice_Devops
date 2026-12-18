#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/static.py
python3 tools/test.py
python3 tools/cloud-test.py
python3 tools/replay-test.py
bash tools/sql-test.sh
bash tools/delivery-test.sh
bash tools/linux-test.sh
python3 tools/pipeline-test.py
python3 tools/extra-test.py
