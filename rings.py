"""Independent diagnostic: ring integrals over physical cross-sections."""

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipkm1


def radius(x, a):
    if a is None:
        return np.sqrt(2 * x * (1 - x))
    if a == 0:
        return 1 - x
    return min(x / a, (1 - x) / (1 - a))


def potential(x, a, T):
    # Unit axial density, uniform azimuth; exact angular average via elliptic K.
    rho = radius(x, a)
    thin = np.exp(-T / 2)
    total = 0.0
    for s, extent in [(-1, x), (1, 1 - x)]:

        def kernel(y):
            h = np.exp(y)
            t = x + s * thin * h
            r = radius(t, a)
            d = h * h + (rho + r) ** 2
            return h * 2 * ellipkm1((h * h + (rho - r) ** 2) / d) / (np.pi * np.sqrt(d))

        pts = [0.0]
        if a and (a - x) * s > 0:
            pts.append(np.log(abs(a - x) / thin))
        total += quad(
            kernel,
            -47,
            np.log(extent / thin),
            points=pts,
            epsabs=2e-11,
            epsrel=2e-12,
            limit=150,
        )[0]
    return total


if __name__ == "__main__":
    for T in (20, 36, 56):
        e = np.sqrt(1 - 2 * np.exp(-T))
        exact = (T + 2 * np.log(1 + e) - np.log(2)) / e
        for a in [None, 0, 0.25, 0.5]:
            d = []
            for x in [0.07, 0.19, 0.36, 0.41, 0.68, 0.86, 0.95]:
                target = (
                    exact
                    if a is None
                    else T + np.log(4 * x * (1 - x) / radius(x, a) ** 2)
                )
                d.append(abs(potential(x, a, T) - target))
            print("T", T, "peak", a, "max discrepancy", max(d))
            if max(d) > (2.0e-9 if a is None else 2.0e-4):
                raise ArithmeticError("ring mismatch")
