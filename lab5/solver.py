from __future__ import annotations
import math

def solve_biquadratic(a: float, b: float, c: float) -> list[float] | None:
    if not all(math.isfinite(value) for value in (a, b, c)):
        raise ValueError("Коэффициенты должны быть конечными действительными числами")

    if a == 0:
        if b == 0:
            return None if c == 0 else []
        t_values = {-c / b}
    else:
        discriminant = b ** 2 - 4 * a * c
        if discriminant < 0:
            return []
        sqrt_d = math.sqrt(discriminant)
        t_values = {
            (-b + sqrt_d) / (2 * a),
            (-b - sqrt_d) / (2 * a),
        }

    roots = set()
    for t in t_values:
        if t == 0:
            roots.add(0.0)
        elif t > 0:
            x = math.sqrt(t)
            roots.add(-x)
            roots.add(x)

    return list(sorted(roots))
