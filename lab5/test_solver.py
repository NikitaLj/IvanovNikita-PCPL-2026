import math

import pytest

from solver import solve_biquadratic

def test_four_distinct_roots():
    # x^4 - 5*x^2 + 4 = 0
    assert solve_biquadratic(1, -5, 4) == pytest.approx([-2, -1, 1, 2])

def test_two_roots():
    # x^4 - 1 = 0
    assert solve_biquadratic(1, 0, -1) == pytest.approx([-1, 1])

def test_negative_discriminant():
    # x^4 + 1 = 0
    assert solve_biquadratic(1, 0, 1) == []

def test_nonnegative_discriminant_but_no_real_x():
    # x^4 + 3*x^2 + 2 = 0: обе подстановки t = x^2 отрицательны
    assert solve_biquadratic(1, 3, 2) == []

def test_repeated_root_in_t():
    # (x^2 - 1)^2 = 0
    assert solve_biquadratic(1, -2, 1) == pytest.approx([-1, 1])

def test_zero_root_and_nonzero_roots():
    # x^4 - 4*x^2 = 0
    assert solve_biquadratic(1, -4, 0) == pytest.approx([-2, 0, 2])

def test_only_zero_root():
    # x^4 = 0
    assert solve_biquadratic(1, 0, 0) == [0.0]

def test_degenerate_to_quadratic():
    # 4*x^2 - 1 = 0
    assert solve_biquadratic(0, 4, -1) == pytest.approx([-0.5, 0.5])

def test_degenerate_to_quadratic_without_real_roots():
    # x^2 + 1 = 0
    assert solve_biquadratic(0, 1, 1) == []

def test_nonzero_constant_equation():
    # 7 = 0
    assert solve_biquadratic(0, 0, 7) == []

def test_zero_equation_has_infinite_solutions():
    # 0 = 0
    assert solve_biquadratic(0, 0, 0) is None

@pytest.mark.parametrize("a,b,c", [
    (math.nan, 1, 2),
    (1, math.inf, 2),
    (1, 2, -math.inf),
])
def test_nonfinite_coefficients_rejected(a, b, c):
    with pytest.raises(ValueError, match="конечными"):
        solve_biquadratic(a, b, c)

def test_solver_has_no_console_side_effects(capsys):
    solve_biquadratic(1, -5, 4)
    assert capsys.readouterr().out == ""
