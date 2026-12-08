from math import isclose

from behave import given, when, then

from solver import solve_biquadratic

@given("коэффициенты A = {a}, B = {b}, C = {c}")
def step_given_coefficients(context, a, b, c):
    context.a = float(a)
    context.b = float(b)
    context.c = float(c)

@when("выполняется решение уравнения")
def step_when_solve(context):
    context.result = solve_biquadratic(context.a, context.b, context.c)

@then('список корней равен "{expected}"')
def step_then_roots(context, expected):
    expected_roots = [float(value.strip()) for value in expected.split(",")]
    assert context.result is not None, "Ожидались корни, получено бесконечно много решений"
    assert len(context.result) == len(expected_roots), (
        f"Ожидалось {expected_roots}, получено {context.result}"
    )
    for actual, desired in zip(context.result, expected_roots):
        assert isclose(actual, desired, rel_tol=1e-9, abs_tol=1e-9), (
            f"Ожидалось {expected_roots}, получено {context.result}"
        )

@then("действительных корней нет")
def step_then_no_roots(context):
    assert context.result == [], f"Ожидался [], получено {context.result}"

@then("решений бесконечно много")
def step_then_infinite_roots(context):
    assert context.result is None, f"Ожидалось None, получено {context.result}"
