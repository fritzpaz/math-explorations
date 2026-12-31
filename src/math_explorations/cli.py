"""CLI entry point for math-explorations."""

from __future__ import annotations

import argparse

from . import hardest_pool_shot, monkey_bars, point_set_topology, rumors_ode

STUDIES = {
    "monkey-bars": monkey_bars.format_report,
    "pool": hardest_pool_shot.format_report,
    "topology": point_set_topology.format_report,
    "rumors": rumors_ode.format_report,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run executable mathematical explorations.")
    parser.add_argument(
        "study",
        nargs="?",
        default="all",
        choices=["all", *STUDIES.keys()],
        help="Which study to run (default: all)",
    )
    args = parser.parse_args(argv)
    keys = list(STUDIES.keys()) if args.study == "all" else [args.study]
    for i, key in enumerate(keys):
        if i > 0:
            print("\n" + "=" * 64 + "\n")
        print(STUDIES[key]())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
