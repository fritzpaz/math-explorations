"""Rumors with Personality: 4-Equation Coupled ODE System.

Adapted from Dabke & Arroyo (2016). Models a closed population of 1,000
students partitioned into Unaware (U), Telling (T), Stopped/declined (S),
and Forgotten (F), comparing baseline persuasion (p = 0.30) against a school
where a share q of storytellers are twice as convincing (p = 0.30 + 0.30 q).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DayRecord:
    day: int
    u: float
    t: float
    s: float
    f: float
    telling: float
    heard: int
    derivatives: tuple[float, float, float, float]


def rumor_rates(
    state: tuple[float, float, float, float],
    p: float,
    forget_days: float,
) -> tuple[float, float, float, float]:
    """Evaluate (U', T', S', F') for the closed-population rumor system."""
    u, t, s, f = state
    reach = 2.0 * u * t
    join = p * reach
    stop = 2.0 * t * (0.4 * t + 0.5 * s)
    forget = t / forget_days
    reminder = 0.4 * t * f
    return (
        -reach,
        join - stop - forget,
        reach - join + stop + reminder,
        forget - reminder,
    )


def simulate_rumor(
    convincing_share: float = 0.5,
    forget_days: float = 7.0,
    days: int = 40,
    steps_per_day: int = 20,
    method: str = "euler",
    population: int = 1000,
) -> list[DayRecord]:
    """Integrate the rumor ODE over `days` days using forward Euler or RK4."""
    if not (0.0 <= convincing_share <= 1.0):
        raise ValueError("convincing_share must be in [0, 1]")
    if forget_days <= 0.0:
        raise ValueError("forget_days must be positive")
    if method not in ("euler", "rk4"):
        raise ValueError("method must be 'euler' or 'rk4'")

    p = 0.30 * (1.0 - convincing_share) + 0.60 * convincing_share
    h = 1.0 / steps_per_day
    state = (0.99, 0.01, 0.0, 0.0)
    history: list[DayRecord] = []

    total_steps = days * steps_per_day
    for step in range(total_steps + 1):
        deriv = rumor_rates(state, p, forget_days)
        if step % steps_per_day == 0:
            history.append(
                DayRecord(
                    day=step // steps_per_day,
                    u=state[0],
                    t=state[1],
                    s=state[2],
                    f=state[3],
                    telling=state[1] * population,
                    heard=round((1.0 - state[0]) * population),
                    derivatives=deriv,
                )
            )
        if step == total_steps:
            break
        if method == "euler":
            state = tuple(x + h * dx for x, dx in zip(state, deriv))  # type: ignore[assignment]
        else:
            k1 = deriv
            s2 = tuple(x + 0.5 * h * d for x, d in zip(state, k1))
            k2 = rumor_rates(s2, p, forget_days)  # type: ignore[arg-type]
            s3 = tuple(x + 0.5 * h * d for x, d in zip(state, k2))
            k3 = rumor_rates(s3, p, forget_days)  # type: ignore[arg-type]
            s4 = tuple(x + h * d for x, d in zip(state, k3))
            k4 = rumor_rates(s4, p, forget_days)  # type: ignore[arg-type]
            state = tuple(
                x + (h / 6.0) * (a + 2.0 * b + 2.0 * c + d)
                for x, a, b, c, d in zip(state, k1, k2, k3, k4)
            )  # type: ignore[assignment]

    return history


def format_report() -> str:
    school_a = simulate_rumor(convincing_share=0.0, forget_days=7.0)
    school_b = simulate_rumor(convincing_share=0.5, forget_days=7.0)
    peak_a = max(school_a, key=lambda r: r.telling)
    peak_b = max(school_b, key=lambda r: r.telling)
    return "\n".join([
        "Rumors with Personality (4-Equation ODE, tau=7 days, N=1000)",
        f"School A (q=0.0, p=0.30): peak {peak_a.telling:.1f} telling on day {peak_a.day}, {school_a[-1].heard} heard by day 40",
        f"School B (q=0.5, p=0.45): peak {peak_b.telling:.1f} telling on day {peak_b.day}, {school_b[-1].heard} heard by day 40",
        f"Additional reach in School B: +{school_b[-1].heard - school_a[-1].heard} students",
    ])
