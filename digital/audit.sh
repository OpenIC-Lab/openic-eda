#!/bin/bash
# Run in the digital image with the repository's digital/ mounted at /audit.
set -euo pipefail
: "${NUM_CORES:=2}"
if (( $# == 0 )); then
  set -- nangate45 asap7 sky130hd sky130hs gf180 gt2n ihp-sg13g2
fi
for p in "$@"; do
  case "$p" in
    nangate45|asap7|sky130hd|sky130hs|gf180|gt2n|ihp-sg13g2) ;;
    *) echo "Unknown GCD platform: $p" >&2; exit 2 ;;
  esac
  run=$(mktemp -d "/work/audit-$p.XXXXXX")
  echo "Audit logs: $run"
  NUM_CORES=$NUM_CORES bash /audit/smoke "$p" > "$run/flow.log" 2>&1 || {
    tail -20 "$run/flow.log"; exit 1
  }
  out=$(head -1 "$run/flow.log")
  echo "GDS verified in $out"
  python3 /audit/route_check.py "$p" "$out/results/$p/gcd/base" "$run"
  if OPENIC_NEGATIVE_TEST=1 python3 /audit/route_check.py "$p" "$out/results/$p/gcd/base" "$run/negative" > "$run/negative.log"; then
    echo "Broken route went undetected" >&2
    exit 1
  fi
  python3 - "$run/negative/route_check.json" <<'PY'
import json, sys
with open(sys.argv[1]) as f:
    split = json.load(f)["split"]
if split < 1:
    sys.exit("Missing negative-control evidence")
print("Disconnected nets detected in negative control:", split)
PY
  for stage in drc lvs; do
    if ! grep -q "^export KLAYOUT_${stage^^}_FILE" "$FLOW_HOME/platforms/$p/config.mk"; then
      echo "$p $stage: no configured deck"
      continue
    fi
    make -C "$FLOW_HOME" DESIGN_CONFIG="./designs/$p/gcd/config.mk" NUM_CORES="$NUM_CORES" WORK_HOME="$out" "$stage" > "$run/$stage.log" 2>&1 || {
      tail -20 "$run/$stage.log"; exit 1
    }
    if [[ $stage == drc ]]; then
      python3 - "$out/reports/$p/gcd/base/6_drc.lyrdb" <<'PY'
import sys
import xml.etree.ElementTree as ET
print("DRC report items:", len(ET.parse(sys.argv[1]).findall(".//item")))
PY
    else
      grep -F 'Netlists match' "$run/lvs.log"
    fi
  done
done
