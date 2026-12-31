"""The Hardest Straight-In Pool Shot (based on R. Mabry, 2010).

Compares the exact smooth-sphere contact geometry against the small-angle
parabolic approximation miss(u) proportional to 4u(1 - u), where
u = (d - D) / (L - D) is the normalized object-ball position.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class ShotResult:
    d: float
    u: float
    cx: float
    cy: float
    beta_rad: float
    miss: float
    approx_miss: float


def small_angle_miss(d: float, length: float, diameter: float, angle_rad: float) -> float:
    """First-order miss distance |theta| * (d - D) * (L - d) / D."""
    return abs(angle_rad) * (d - diameter) * (length - d) / diameter


def exact_shot(d: float, length: float, diameter: float, angle_rad: float) -> ShotResult:
    """Compute exact impact point (cx, cy), deflection beta, and miss at pocket."""
    if not (diameter <= d <= length):
        raise ValueError("d must satisfy diameter <= d <= length")
    r = diameter / 2.0
    sin_a = math.sin(angle_rad)
    perp = d * sin_a
    if abs(perp) > diameter:
        raise ValueError("Cue ball misses the object ball completely at this angle")

    # Contact point via ray-circle intersection (equivalent to D sin(beta + theta) = d sin(theta)).
    travel = d * math.cos(angle_rad) - math.sqrt(max(0.0, diameter * diameter - perp * perp))
    cx = travel * math.cos(angle_rad)
    cy = travel * math.sin(angle_rad)
    beta = math.asin(max(-1.0, min(1.0, perp / diameter))) - angle_rad
    miss = -(length - d) * cy / (d - cx) if d != cx else 0.0
    u = (d - diameter) / (length - diameter)
    return ShotResult(
        d=d,
        u=u,
        cx=cx,
        cy=cy,
        beta_rad=beta,
        miss=miss,
        approx_miss=small_angle_miss(d, length, diameter, angle_rad),
    )


def find_hardest_position(
    length: float = 400.0,
    diameter: float = 28.0,
    angle_deg: float = 0.65,
    samples: int = 2000,
) -> ShotResult:
    """Grid-search usable positions u in [0, 1] for the maximum exact miss."""
    angle_rad = math.radians(angle_deg)
    best: ShotResult | None = None
    for i in range(samples + 1):
        d = diameter + (length - diameter) * i / samples
        if abs(d * math.sin(angle_rad)) > diameter:
            break
        res = exact_shot(d, length, diameter, angle_rad)
        if best is None or abs(res.miss) > abs(best.miss):
            best = res
    assert best is not None
    return best


def format_report() -> str:
    length, diameter = 400.0, 28.0
    lines = [
        "The Hardest Straight-In Pool Shot (L=400, D=28)",
        "Small-angle peak: u = 0.500 (d = (L + D) / 2 = 214.0)",
        "",
        "  Angle (deg) | Peak u | Peak d  | Exact miss (D) | Approx miss (D)",
        "  ------------+--------+---------+----------------+----------------",
    ]
    for deg in (0.10, 0.65, 1.50, 3.00):
        peak = find_hardest_position(length=length, diameter=diameter, angle_deg=deg)
        lines.append(
            f"  {deg:10.2f}  | {peak.u:6.3f} | {peak.d:7.2f} | {abs(peak.miss) / diameter:14.4f} | {peak.approx_miss / diameter:15.4f}"
        )
    return "\n".join(lines)
