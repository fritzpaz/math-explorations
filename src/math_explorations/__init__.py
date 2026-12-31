"""Executable mathematical explorations from undergraduate mathematics studies."""

from .hardest_pool_shot import exact_shot, find_hardest_position, small_angle_miss
from .monkey_bars import build_triangle, diagonal_column, finite_differences
from .point_set_topology import burnside_summary, classify_four_point_topologies, is_topology
from .rumors_ode import rumor_rates, simulate_rumor

__all__ = [
    "build_triangle",
    "burnside_summary",
    "classify_four_point_topologies",
    "diagonal_column",
    "exact_shot",
    "find_hardest_position",
    "finite_differences",
    "is_topology",
    "rumor_rates",
    "simulate_rumor",
    "small_angle_miss",
]
