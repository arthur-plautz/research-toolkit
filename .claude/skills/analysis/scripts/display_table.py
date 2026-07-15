#!/usr/bin/env python3
"""
Display a CSV table as a markdown table in the terminal.

Usage:
    python display_table.py <csv_path> [<csv_path2> ...]

Each CSV is expected to have an index column plus one shared "axis" column
(the first data column) followed by one column per seed/run.
"""
import sys
import numpy as np
import pandas as pd


def _seed_key(s: str) -> int:
    digits = "".join(filter(str.isdigit, s))
    return int(digits) if digits else 0


def fmt(v: object) -> str:
    if isinstance(v, float) and np.isnan(v):
        return "—"
    if isinstance(v, (float, np.floating)):
        return f"{v:.1f}"
    return str(v)


def print_md_table(csv_path: str) -> None:
    df = pd.read_csv(csv_path, index_col=0)
    axis_col = df.columns[0]
    seed_cols = sorted([c for c in df.columns if c != axis_col], key=_seed_key)
    df = df[[axis_col] + seed_cols]

    title = csv_path.rsplit("/", 1)[-1].replace(".csv", "")
    print(f"### {title}\n")

    header = f"| tick | {axis_col} | " + " | ".join(seed_cols) + " |"
    sep    = "|" + "|".join(["---"] * (len(seed_cols) + 2)) + "|"
    print(header)
    print(sep)

    for idx, row in df.iterrows():
        vals = " | ".join(fmt(row[c]) for c in seed_cols)
        tick = f"**{idx}**" if idx % 2 == 0 else str(idx)
        print(f"| {tick} | {row[axis_col]} | {vals} |")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python display_table.py <csv_path> [<csv_path2> ...]")
        sys.exit(1)
    for path in sys.argv[1:]:
        print_md_table(path)
