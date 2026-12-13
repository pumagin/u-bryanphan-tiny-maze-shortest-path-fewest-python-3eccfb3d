# Tiny Maze Shortest Path: Fewest Python Bytes Wins

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/competitions/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/pumagin/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/rank.svg)](https://make.fun/competitions/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/pumagin/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/reward.svg)](https://make.fun/competitions/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

`main.py` is the golfed entry; `readable.py` is the same program written
clearly. Both read the single input file from `MAKEFUN_INPUT_DIR`
(fallback `/input`) and write answers to `MAKEFUN_OUTPUT_DIR`
(fallback `/output`), one shortest-path length per maze, `-1` if the
exit is unreachable.

The maze rows are joined with `#` and padded with wall rows, so the
stride is `cols + 1` and any step off the grid lands on a wall. A
breadth-first search then expands one frontier per step until it
reaches `E` or runs out of cells.

---
Referral: `z9221bm1`
