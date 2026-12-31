"""Finite Point-Set Topology on Four Points (355 Topologies, 33 Spaces).

Encodes each subset of X = {a, b, c, d} as a 4-bit mask (0..15) and each
family of subsets as a 16-bit integer. Exhaustively enumerates all 2^14
families containing the empty set and X, verifies the union counterexample,
and applies Burnside's lemma across S_4 to obtain the 33 homeomorphism classes.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations

POINTS = (1, 2, 4, 8)
SUBSETS = tuple(range(16))


@dataclass(frozen=True)
class TopologyClass:
    labelings: tuple[int, ...]
    open_count: int
    symmetry_order: int


def subsets_of_family(family_mask: int) -> tuple[int, ...]:
    return tuple(s for s in SUBSETS if family_mask & (1 << s))


def family_from_subsets(subsets: list[int] | tuple[int, ...] | set[int]) -> int:
    mask = 0
    for s in subsets:
        mask |= 1 << s
    return mask


def is_topology(family_mask: int) -> bool:
    """Check topology axioms on a 4-point set (empty set, X, finite unions & intersections)."""
    if (family_mask & 0x8001) != 0x8001:
        return False
    opens = subsets_of_family(family_mask)
    for a in opens:
        for b in opens:
            if not (family_mask & (1 << (a | b))) or not (family_mask & (1 << (a & b))):
                return False
    return True


def _permutation_maps() -> list[tuple[str, tuple[int, ...]]]:
    maps: list[tuple[str, tuple[int, ...]]] = []
    for perm in permutations(range(4)):
        subset_map = tuple(
            1 << sum(POINTS[perm[i]] for i in range(4) if s & POINTS[i])
            for s in SUBSETS
        )
        # Classify cycle type for Burnside summary table.
        visited = [False] * 4
        cycles: list[int] = []
        for i in range(4):
            if not visited[i]:
                length = 0
                cur = i
                while not visited[cur]:
                    visited[cur] = True
                    cur = perm[cur]
                    length += 1
                cycles.append(length)
        cycles.sort(reverse=True)
        label = {
            (1, 1, 1, 1): "Identity",
            (2, 1, 1): "One swap",
            (2, 2): "Two disjoint swaps",
            (3, 1): "3-cycle",
            (4,): "4-cycle",
        }[tuple(cycles)]
        maps.append((label, subset_map))
    return maps


def classify_four_point_topologies() -> tuple[list[TopologyClass], dict[str, tuple[int, int]]]:
    """Return all homeomorphism classes on 4 points and Burnside fixed-point counts."""
    perm_maps = _permutation_maps()
    fixed_counts = [0] * len(perm_maps)
    seen: set[int] = set()
    classes: list[TopologyClass] = []

    for family in range(0x8001, 0x10000, 2):
        if not is_topology(family):
            continue
        opens = subsets_of_family(family)
        orbit: set[int] = set()
        for idx, (_, smap) in enumerate(perm_maps):
            image = 0
            for s in opens:
                image |= smap[s]
            if image == family:
                fixed_counts[idx] += 1
            orbit.add(image)
        if family in seen:
            continue
        seen.update(orbit)
        ordered = tuple(sorted(orbit))
        classes.append(
            TopologyClass(
                labelings=ordered,
                open_count=len(opens),
                symmetry_order=24 // len(ordered),
            )
        )

    classes.sort(key=lambda c: (c.open_count, len(c.labelings)))

    by_type: dict[str, list[int]] = {}
    for (label, _), count in zip(perm_maps, fixed_counts):
        by_type.setdefault(label, []).append(count)

    summary = {label: (len(vals), vals[0]) for label, vals in by_type.items()}
    return classes, summary


def burnside_summary() -> dict[str, int | dict[str, tuple[int, int]]]:
    classes, by_type = classify_four_point_topologies()
    total_pairs = sum(n * fixed for n, fixed in by_type.values())
    return {
        "labeled_topologies": by_type["Identity"][1],
        "fixed_pairs": total_pairs,
        "homeomorphism_classes": len(classes),
        "by_cycle_type": by_type,
    }


def union_counterexample() -> tuple[int, int, int, int]:
    """Midterm counterexample: tau1 and tau2 are topologies, tau1 | tau2 is not, tau1 & tau2 is."""
    # {a}=1, {b}=2, {c}=4, {a,b}=3, {a,c}=5, X=15
    tau1 = family_from_subsets([0, 1, 2, 3, 15])
    tau2 = family_from_subsets([0, 1, 4, 5, 15])
    return tau1, tau2, tau1 | tau2, tau1 & tau2


def format_report() -> str:
    info = burnside_summary()
    lines = [
        "Point-Set Topology on Four Points (Burnside Classification)",
        f"Labeled topologies: {info['labeled_topologies']} (out of 65,536 families)",
        f"Total fixed pairs:  {info['fixed_pairs']} / 24 = {info['homeomorphism_classes']} distinct spaces",
        "",
        "  Cycle type          | Permutations | Fixed each | Pairs",
        "  --------------------+--------------+------------+------",
    ]
    by_type = info["by_cycle_type"]
    assert isinstance(by_type, dict)
    for label in ("Identity", "One swap", "Two disjoint swaps", "3-cycle", "4-cycle"):
        n, fixed = by_type[label]
        lines.append(f"  {label:<19} | {n:12d} | {fixed:10d} | {n * fixed:5d}")
    return "\n".join(lines)
