"""Exterior first-mode test for circular tangent cones. Angles in degrees."""

import argparse
from flint import arb, ctx

ctx.prec = 224


def need(b):
    if not b:
        raise ValueError("not certified")


def leg(angle, n=300):
    # P_{1/2}(-cos theta). All series terms after the first are negative.
    x = (1 + (angle * arb.pi() / 180).cos()) / 2
    need(0 < x and x < 1)
    term = arb(1)
    value = arb(1)
    for k in range(1, n + 1):
        term *= x * (2 * k - 3) * (2 * k + 1) / (4 * k * k)
        value += term
    err = abs(term) * x / (1 - x)
    return value + arb(0, err.abs_upper())


def exclude(angle, n=300):
    need(0 < angle and angle < 90)
    z = leg(angle, n)
    need(z > 0)
    return z


def test():
    a = arb("49.29008929210")
    b = arb("49.29008929211")
    need(leg(a) < 0)
    print("at lower and upper endpoints", leg(a).str(10), exclude(b).str(10))
    print("positive value at 50 degrees", exclude(arb(50)).str(12))
    for angle, n in [(49, 300), (0, 100), (90, 100), (91, 300), (50, 1)]:
        try:
            exclude(arb(angle), n)
        except ValueError:
            continue
        raise ArithmeticError("uncertified angle accepted", angle, n)
    print("five controls rejected")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degrees")
    args = parser.parse_args()
    if args.degrees is None:
        test()
    else:
        print("excluded as a circular tangent half-angle", exclude(arb(args.degrees)))
