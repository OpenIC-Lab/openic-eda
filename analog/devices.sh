#!/bin/bash
set -eu
x=/pdks/gf180mcuD/libs.tech/xschem
n=0
bad=0
for f in "$x"/tests/test_*.sch; do
  b=$(basename "$f" .sch)
  mkdir "$b"
  cd "$b"
  if timeout 30 xschem -n -q -x -s --rcfile "$x/xschemrc" -o "$PWD" "$f" >x.log 2>&1 &&
     grep -qi '^[XD]' "$b.spice" &&
     timeout 60 ngspice -b "$b.spice" >sim.log 2>&1 &&
     ! grep -Eqi 'error:|fatal|simulation interrupted|simulation aborted' sim.log &&
     grep -Eq 'No. of Data Rows : +[1-9]' sim.log && test -s "$b.raw"; then
    echo "PASS $b $(grep 'No. of Data Rows' sim.log|tail -1)"
  else
    echo "FAIL $b"
    bad=$((bad+1))
  fi
  n=$((n+1))
  cd ..
done
echo "Total=$n failures=$bad"
test "$n" -eq 58 && test "$bad" -eq 0
