# math-explorations

Zero-dependency executable Python implementations and verification suites for four undergraduate mathematics projects: combinatorics, geometry, finite point-set topology, and differential equations.

## Projects

1. **The Monkey Bars Triangle (`monkey_bars.py`)**
   - OEIS Challenge P419 (MAT 485 Senior Seminar).
   - Uses Fibonacci numbers as recursive term-count instructions (padding missing left entries with ones) to generate a triangle whose diagonal columns collapse to constant ones after `col - 1` forward differences.
2. **The Hardest Straight-In Pool Shot (`hardest_pool_shot.py`)**
   - Based on R. Mabry (2010) (MAT 485 Senior Seminar).
   - Compares exact smooth-sphere contact deflection `beta = arcsin((d / D) sin |theta|) - |theta|` and `miss = (L - d) tan(beta)` against the small-angle parabolic law `4u(1 - u)` (peaking at `u = 1/2`, half a ball diameter past the midpoint) and solves for the peak shift at finite aiming errors.
3. **Point-Set Topology on Four Points (`point_set_topology.py`)**
   - MAT 490 Point-Set Topology.
   - Exhaustively checks all `2^14 = 16,384` subset families containing `empty` and `X` to find all **355** labeled topologies, verifies the midterm union counterexample (`tau1 U tau2` fails while `tau1 ∩ tau2` holds), and applies Burnside's lemma over `S_4` (`792 / 24 = 33` homeomorphism classes).
4. **Rumors with Personality (`rumors_ode.py`)**
   - Adapted from Dabke & Arroyo (2016) (MAT 305 Differential Equations).
   - Integrates the 4-equation closed-population rumor ODE `(U, T, S, F)` with forward Euler and RK4, verifying exact conservation (`U + T + S + F = 1`, `sum(derivatives) = 0`) and measuring reach gains as persuasion share `q` varies.

## Quick Start

Requires Python 3.10+. No external packages needed.

```bash
# Run all four studies
PYTHONPATH=src python3 -m math_explorations

# Run a single study
PYTHONPATH=src python3 -m math_explorations monkey-bars
PYTHONPATH=src python3 -m math_explorations pool
PYTHONPATH=src python3 -m math_explorations topology
PYTHONPATH=src python3 -m math_explorations rumors

# Run the full mathematical verification suite
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

Apache License 2.0. See [LICENSE](./LICENSE).
