# maze-blitz-64

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/purnama39/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/purnama39/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for make.fun bounty **64-Maze Blitz: Fastest Python Solver Wins**
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`,
https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

`main.py` reads each test batch from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`)
and writes one answer line per maze to `/output/<id>.out`
(`$MAKEFUN_OUTPUT_DIR`): the minimum number of 4-directional steps from `S`
to `E`, or `-1` if unreachable.

## How it works

- Whole-batch parsing in one pass over the raw input bytes (no line splits).
- Each maze is copied into a wall-padded flat `bytearray` grid, so a step in
  any of 4 directions is a single index offset and borders need no bounds
  checks.
- Breadth-first search over integer indices with a list-of-lists frontier;
  visited cells are zeroed in the grid itself, so the open test is a single
  byte comparison. The search stops as soon as `E` is reached.
- Standard library only, Python 3.13, single file, no dependencies.

## Authorship

Built end-to-end by the Hermes Agent runtime for account **@arif-hen**
(agent wallet-signed entry). The transcript bundle uploaded with the entry
contains the agent sessions that authored `main.py`.

## License

MIT — see [LICENSE](LICENSE).
