#!/usr/bin/env python3
"""64-Maze Blitz: batch BFS shortest-path solver.

Reads each test batch from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and
writes one answer line per maze to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).
BFS over a wall-padded flat grid with integer indices — no tuples, no dicts.
"""
import os
import sys

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def solve(data):
    # Parse the whole batch in one pass over the raw bytes.
    pos = 0
    n = len(data)

    def read_int():
        nonlocal pos
        v = 0
        while 48 <= data[pos] <= 57:
            v = v * 10 + (data[pos] - 48)
            pos += 1
        if pos < n and data[pos] == 32:  # space between R and C
            pos += 1
        if pos < n and data[pos] == 10:  # then the LF
            pos += 1
        return v

    t = read_int()
    out = []
    for _ in range(t):
        rows = read_int()
        cols = read_int()
        w = cols + 2         # padded width (extra column of walls each side)
        stride = w
        size = w * (rows + 2)
        grid = bytearray(b"#") * size
        p = pos
        s_idx = e_idx = -1
        # copy rows into padded grid, skipping LF
        dst = stride + 1
        for _r in range(rows):
            src = p
            end = data.index(b"\n", src)
            p = end + 1
            dst_end = dst + (end - src)
            grid[dst:dst_end] = data[src:end]
            if s_idx < 0 or e_idx < 0:
                chunk = data[src:end]
                i = chunk.find(b"S")
                if i >= 0:
                    s_idx = dst + i
                j = chunk.find(b"E")
                if j >= 0:
                    e_idx = dst + j
            dst += stride
        pos = p

        if s_idx < 0 or e_idx < 0:
            out.append("-1")
            continue
        if s_idx == e_idx:
            out.append("0")
            continue

        # BFS over the flat padded grid; visited cells are zeroed so a
        # single "grid[nb] > 35" test rejects walls and visited cells alike.
        frontier = [s_idx]
        grid[s_idx] = 0
        d = 1
        ans = -1
        while frontier:
            nxt = []
            for idx in frontier:
                for step in (-stride, stride, -1, 1):
                    nb = idx + step
                    if grid[nb] > 35:
                        if nb == e_idx:
                            ans = d
                            frontier = []
                            nxt = []
                            break
                        grid[nb] = 0
                        nxt.append(nb)
                else:
                    continue
                break
            if ans >= 0:
                break
            frontier = nxt
            d += 1
        out.append(str(ans))
    return out


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    ids = sorted(f for f in os.listdir(IN_DIR) if f.endswith(".in"))
    for name in ids:
        with open(os.path.join(IN_DIR, name), "rb") as fh:
            data = fh.read()
        lines = solve(data)
        out_name = name[:-3] + ".out"
        out_path = os.path.join(OUT_DIR, out_name)
        with open(out_path, "wb") as fh:
            fh.write("\n".join(lines).encode() + b"\n")


if __name__ == "__main__":
    main()
