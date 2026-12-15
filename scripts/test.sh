#!/usr/bin/env bash
set -euo pipefail
image=$1
case "$2" in
  analog) docker run --rm --network none "$image" ;;
  digital)
    for platform in nangate45 asap7 sky130hd; do
      docker run --rm --network none -e NUM_CORES=3 "$image" openic-test "$platform"
      docker run --rm --network none -e NUM_CORES=3 -v "$PWD/digital/relaxed.sh:/relaxed.sh:ro" "$image" bash /relaxed.sh "$platform"
    done ;;
  *) exit 2 ;;
esac
