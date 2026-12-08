from __future__ import annotations
import sys
import math
from solver import solve_biquadratic
...

from solver import solve_biquadratic

def read_float(name: str, value: str | None = None) -> float:
    while True:
        if value is None:
            value = input(f"Введите коэффициент {name}: ")

        try:
            number = float(value)
            if not math.isfinite(number):
                raise ValueError("Неконечное число")
            return number
        except (TypeError, ValueError):
            print(f"Некорректное значение {name}: {value}")
            value = None

def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    a = read_float("A", args[0] if len(args) > 0 else None)
    b = read_float("B", args[1] if len(args) > 1 else None)
    c = read_float("C", args[2] if len(args) > 2 else None)

    print(f"\nУравнение: {a}x^4 + {b}x^2 + {c} = 0")
    roots = solve_biquadratic(a, b, c)

    if roots is None:
        print("Бесконечно много решений.")
    elif not roots:
        print("Действительных корней нет.")
    else:
        print("Действительные корни:")
        for root in roots:
            print(root)

if __name__ == "__main__":
    main()
