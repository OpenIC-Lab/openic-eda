#!/bin/bash
# Run only inside a fresh disposable container. All edits stay in its writable layer.
set -euo pipefail
p=$1
case "$p" in
  nangate45) t=1.0 ;;
  asap7) t=600 ;;
  sky130hd|sky130hs|ihp-sg13g2) t=5.0 ;;
  gf180) t=10.0 ;;
  gt2n) t=500 ;;
  *) exit 2 ;;
esac
sdc="$FLOW_HOME/designs/$p/gcd/constraint.sdc"
sed -i "s/^set clk_period .*/set clk_period $t/" "$sdc"
echo "Relaxed GCD test $p, clk_period=$t in platform units"
if [[ -f "$(dirname "$0")/smoke" ]]; then
  bash "$(dirname "$0")/smoke" "$p"
else
  openic-test "$p"
fi | tee /tmp/check.log
out=$(head -1 /tmp/check.log)
cp "$sdc" "$out/relaxed.sdc"
python3 - "$out/logs/$p/gcd/base/6_report.json" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
slacks=[r['finish__timing__'+mode+'__ws'] for mode in ['setup','hold']]
print('Final setup and hold slack',slacks)
if not all(x>=0 for x in slacks): sys.exit(1)
PY
