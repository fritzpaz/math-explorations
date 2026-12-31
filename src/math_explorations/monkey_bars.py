"""The Monkey Bars Triangle (OEIS Challenge P419).

Each generation starts from two implicit leading ones and uses the previous
generation's entries as term counts. If an instruction asks for more prior
terms than exist in the current row, the missing slots are filled with ones.
"""

from __future__ import annotations


def build_triangle(size: int = 12) -> list[list[int]]:
    """Build `size` generations of the Monkey Bars array.

    Generation 0 is the constant-2 instruction seed (producing Fibonacci in
    generation 1). Generation k has `size - k` entries.
    """
    if size < 2:
        raise ValueError("size must be at least 2")
    seq: list[list[int]] = [[2] * size]
    for k in range(1, size):
        row: list[int] = []
        for j in range(size - k):
            n = seq[k - 1][j]
            tail = row[-n:] if n > 0 else []
            ones_needed = max(0, n - len(tail))
            row.append(sum(tail) + ones_needed)
        seq.append(row)
    return seq


def diagonal_column(seq: list[list[int]], col: int, length: int | None = None) -> list[int]:
    """Extract 1-indexed diagonal column `col` (reading down-left in the triangle).

    Column 1 is the all-2s left edge; column 2 is [3, 4, 5, 6, ...];
    column 3 is [5, 9, 14, 20, 27, ...].
    """
    if col < 1:
        raise ValueError("col must be >= 1")
    j = col - 1
    values = [row[j] for row in seq[1:] if j < len(row)]
    return values[:length] if length is not None else values


def finite_differences(values: list[int], steps: int) -> list[list[int]]:
    """Compute iterated forward differences for `steps` rounds."""
    if steps < 0:
        raise ValueError("steps must be >= 0")
    levels = [list(values)]
    cur = list(values)
    for _ in range(steps):
        if len(cur) < 2:
            break
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
        levels.append(cur)
    return levels


def format_report(size: int = 10) -> str:
    seq = build_triangle(size)
    lines = ["The Monkey Bars Triangle (OEIS Challenge P419)", ""]
    for i in range(min(8, size - 1)):
        row_vals = [seq[i - x + 1][x] for x in range(i + 1)]
        lines.append("  " + "  ".join(f"{v:4d}" for v in row_vals))
    lines.append("")
    for col in (2, 3, 4):
        vals = diagonal_column(seq, col, length=6)
        diffs = finite_differences(vals, col - 1)
        lines.append(f"Column {col}: {vals} -> {col - 1} difference(s): {diffs[-1]}")
    return "\n".join(lines)
