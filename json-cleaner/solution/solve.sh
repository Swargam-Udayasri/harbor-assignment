#!/bin/bash
set -e

python3 - <<EOF
import json

with open("/app/input.json") as f:
    data = json.load(f)

filtered = [u for u in data if u["active"]]

with open("/app/output.json", "w") as f:
    json.dump(filtered, f, indent=2)
EOF
