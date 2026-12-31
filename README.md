# math-explorations

Archive of four undergraduate mathematics projects from **Rollins College (Fall 2022)**, refactored into clean, zero-dependency Python implementations with automated mathematical verification tests.

## Projects (Rollins College · Fall 2022)

1. **The Monkey Bars Triangle (`monkey_bars.py`)** · *MAT 485 Senior Seminar, Fall 2022*
   - Explores OEIS Challenge P419.
   - Uses Fibonacci numbers as recursive term-count instructions (padding missing left entries with ones) to build a triangle whose diagonal columns collapse to constant ones after `col - 1` forward differences.
2. **The Hardest Straight-In Pool Shot (`hardest_pool_shot.py`)** · *MAT 485 Senior Seminar, Fall 2022*
   - Based on R. Mabry, *The Hardest Straight-In Pool Shot* (2010).
   - Compares exact smooth-sphere contact deflection `beta = arcsin((d / D) sin |theta|) - |theta|` and `miss = (L - d) tan(beta)` against the small-angle parabolic law `4u(1 - u)` (peaking at `u = 1/2`, half a ball diameter past the midpoint) and solves for the peak shift at finite aiming errors.
3. **Point-Set Topology on Four Points (`point_set_topology.py`)** · *MAT 490 Point-Set Topology, Fall 2022*
   - Exhaustively checks all `2^14 = 16,384` subset families containing `empty` and `X` to find all **355** labeled topologies, verifies the midterm union counterexample (`tau1 U tau2` fails while `tau1 ∩ tau2` holds), and applies Burnside's lemma over `S_4` (`792 / 24 = 33` homeomorphism classes).
4. **Rumors with Personality (`rumors_ode.py`)** · *MAT 305 Differential Equations, Fall 2022*
   - Adapted from Dabke & Arroyo, *Rumors with Personality* (2016).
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
