"""Variance check and illustration of the axial selection term."""

import numpy as np
from math import pi, log, log1p
from scipy.integrate import quad
import matplotlib.pyplot as plt


def var(a):
    return pi * pi / 3 - (4 * log(a) * log1p(-a) if 0 < a < 1 else 0)


def check():
    err = 0.0
    for a in [0, 0.001, 0.01, 0.05, 0.1, 0.25, 0.5, 0.65, 0.9, 0.999, 1]:

        def radius(x):
            if not a:
                return 1 - x
            if a == 1:
                return x
            return min(x / a, (1 - x) / (1 - a))

        vals = [
            quad(
                lambda x: log(x * (1 - x) / radius(x) ** 2) ** k,
                0,
                1,
                points=[a],
                epsabs=2e-10,
                epsrel=2e-10,
            )[0]
            for k in (1, 2)
        ]
        err = max(err, abs(vals[0]), abs(vals[1] - var(a)))
    print("eleven profiles, maximum integral discrepancy", err)
    if err > 2e-8:
        raise ArithmeticError


def draw():
    fig = plt.figure(figsize=(10, 4.5), facecolor="white")
    navy = "#162f4c"
    fig.text(
        0.05,
        0.90,
        "Which end carries the width?",
        color=navy,
        weight="bold",
        fontsize=18,
    )
    fig.text(
        0.05,
        0.82,
        "Same volume and leading surface cost. Larger variance lowers the first shape-dependent energy term.",
        color=navy,
        fontsize=10,
    )
    ax = fig.add_axes([0.51, 0.17, 0.445, 0.545])
    a = np.linspace(0, 1, 601)
    ax.plot(a, [var(z) for z in a], lw=2.2, c=navy)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.22)
    ax.set_xlim(-0.03, 1.03)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_xlabel("Peak position a", color=navy)
    ax.set_ylabel("Variance", color=navy)
    for i, (p, c) in enumerate([(0, "#006f60"), (0.25, "#286cbb"), (0.5, "#bb5824")]):
        z = fig.add_axes([0.155, 0.57 - i * 0.193, 0.25, 0.145])
        z.fill([0, p, 1, p], [0, 1, 0, -1], alpha=0.19, color=c)
        z.plot([0, p, 1, p, 0], [0, 1, 0, -1, 0], c=c, lw=1.8)
        z.axis("off")
        fig.text(
            0.052, 0.633 - i * 0.193, f"a = {p:g}", fontsize=11, color=c, weight="bold"
        )
        ax.scatter([p, 1 - p], [var(p)] * 2, s=55, zorder=3, color=c)
    fig.text(
        0.05,
        0.047,
        "Axial sections shown with transverse magnification",
        fontsize=8,
        color=navy,
    )
    fig.savefig("profiles.png", dpi=175)


if __name__ == "__main__":
    check()
    draw()
