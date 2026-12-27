# Can a convex conducting drop of finite charge minimize its energy with a pointed tip?

This is a three-dimensional specification of the conical-singularity question of [Goldman and Ruffini, §4(ii)](https://arxiv.org/pdf/1709.04660v1#page=11). A tip means the closed tangent cone has no straight line. The question concerns the global minimum of area plus squared charge times inverse Newtonian capacity, at fixed volume and subject to convexity. See [the analysis](proof.pdf) or [text](proof.md) for all conventions.

**Open part.** Prove the existence of one finite charge and one minimizer with such a point, or rule out such a point for every minimizer at every finite positive charge. Even an accurate computed shape cannot distinguish arbitrarily fine rounding from a genuine vertex.

## Partial results for review

- Pages 2–6: a cut and charge transfer exclude exterior spherical Dirichlet eigenvalues above 3/4. For circular cones the resulting half-angle ceiling is between 49.29008929210 and 49.29008929211 degrees. This does not impose equality.
- Pages 7–15: a uniform three-term electrical expansion with arbitrary bounded convex sections in the normalized coordinates.
- Pages 16–24: global minimizers approach a single cone up to reversal, with a possibly displaced disk base, when the diameter is scaled to one and transverse lengths multiplied by the square root of the diameter. In particular central symmetry is impossible at sufficiently large charge. This assertion is about a limit; the finite-charge existence question remains.
- Pages 25–26: independent control and sources. See [audit notes](log.md) for limitations.

![How electrostatic energy distinguishes the cones](profiles.png)

## Checks

Tested with Python 3.12.3, python-flint 0.9.0, SciPy 1.18.1, NumPy 2.5.5 and Matplotlib 3.11.2. Only python-flint is needed for the angular test.

```sh
python -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
python angle.py
python angle.py --degrees 50
python rings.py
MPLBACKEND=Agg python profiles.py
```

[angle.py](angle.py) accepts a decimal interior half-angle in degrees. Successful return for a supplied angle means the circular cone is excluded by the test, assuming Theorem 1. Rejection (for example 49 degrees) does not establish admissibility. With no input it checks both signs, one exclusion and five rejection cases. It uses 224-bit Arb ball arithmetic and a geometric tail.

[rings.py](rings.py) integrates a prescribed shell potential via complete elliptic integrals. [profiles.py](profiles.py) checks both centered integrals at eleven peak positions and regenerates the plot. These two scripts are floating-point diagnostics; the analysis is independent of them. No script checks global optimality or proves the limiting theorem.

To rebuild with Pandoc, TeX Live and the fonts in [layout.tex](layout.tex):

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

[Development excerpts](development.jsonl) include selected literature checks, code drafts, progress notes, proof sections and validation outputs. This is not a full transcript.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), proposers, equal contributions (50% each) including equal supervision and computing resources. The underlying literature question belongs to the cited researchers. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code, verification and writing.

Text, figure and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The pinned materials may be archived and redistributed by OpenRSI Foundation under these licenses.
