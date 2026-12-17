#!/bin/sh
set -eu
python3 - <<'PY'
from pathlib import Path
names=[Path('clean')/f'{f:04d}.png' for f in range(1,2701,9)]
assert sorted(Path('clean').glob('*.png'))==names, 'Expected exactly 300 cleaned PNG frames'
PY
ffmpeg -loglevel error -y -framerate 10 -pattern_type glob -i 'clean/*.png' -vf 'fps=30' -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart Moments-preview.mp4
