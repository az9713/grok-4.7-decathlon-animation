#!/bin/bash
set -u
export MH_DATA=/tmp/tools/makehuman/makehuman/data
export PYTHONUNBUFFERED=1
BL=/tmp/tools/blender-5.3.1-linux-x64/blender
OUT=/tmp/filmwork/raw
mkdir -p "$OUT"
render() {
  local scene="$1" range="$2"
  echo "START $scene $range $(date -u +%H:%M:%S)"
  "$BL" -b -P /tmp/filmwork/film.py -- "$scene" "$OUT" 640 268 2 "$range" > "/tmp/filmwork/raw/${scene}.log" 2>&1
  echo "DONE $scene $range exit:$? $(date -u +%H:%M:%S)"
}
render s00 86-154
render s01 29-88
render s02 173-198
render s05 236-270
render s09 92-190
render s10 370-558
render s03 44-205
render s07 87-248
render s08 97-346
echo ALL_DONE $(date -u +%H:%M:%S)
