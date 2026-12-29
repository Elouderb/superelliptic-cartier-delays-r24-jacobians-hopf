# Universal Kummer-Orbit Cartier Delays, Superelliptic Class-Number and r = 24 Extremality Laws, Multi-Dimensional Jacobian Union-Delay, Spin-Double-Cover 2-Adic Flows, and Faa di Bruno Hopf Integrality

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25768428.svg)](https://doi.org/10.5281/zenodo.25768428)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--2902--7856-A6CE39?logo=orcid)](https://orcid.org/0009-0003-2902-7856)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper-CC%20BY%204.0-lightgrey.svg)](LICENSE-PAPER.txt)
[![Code License: GPL v3](https://img.shields.io/badge/Code-GPLv3-blue.svg)](LICENSE)

**Author:** Ethan Louderback ([ORCID: 0009-0003-2902-7856](https://orcid.org/0009-0003-2902-7856))  
**Zenodo DOI:** [10.5281/zenodo.25768428](https://doi.org/10.5281/zenodo.25768428) ([Zenodo Record](https://zenodo.org/records/25768428))  
**MSC (2020):** Primary 11G20, 14L05, 11S80, 16T05; Secondary 11R29, 11N37, 14H40, 15A66, 11L40  
**Manuscript PDF:** [`paper/main.pdf`](paper/main.pdf)  
**Parent Research Archive:** [`Elouderb/operator_theory` (`65939e6`)](https://github.com/Elouderb/operator_theory/tree/65939e6)

---

## Abstract

We establish a unified arithmetic, geometric, and Hopf-algebraic theory governing p-adic operator-power denominators, formal-group heights, and p-adic convergence radii of polynomial, superelliptic, non-commutative Clifford, and Hopf-algebraic formal flows. For any polynomial derivation D_P = P(Y)d_Y (p not| P(0)), the exact first failure degree of (1/m!)D_P^m is a prime power m_min(P, p) = p^1+s_* with unit valuation deficit v_p = 1, governed by the characteristic-p Cartier p-curvature identity. On cyclic covers C_r,d,epsilon : W^r = 1 + epsilonY^d, we prove the *Universal Superelliptic Kummer-Orbit Cartier-Delay Law*: every wild prime p | d (p not| r) is p-free (R_p = 1), while in the holomorphic regime (r < d) every tame prime p not| rd obeys m_min = p^r_* with zero small-prime exceptions, where r_*(r, d, p) = min{j >= 1 : (p^-j mod d)/d <= (p^-j mod r)/r}.

While every single non-exact superelliptic differential is pinned at global delay density delta_>=2 = 1/2, we prove three sharp escape hatches: (A) cyclotomic splitting (p = 1 mod r) breaks 50% to 1 - 1/r -> 100%; (B) the cubic-or-higher delay density delta_>=3(r, d) obeys exact Berndt-Dirichlet class-number laws and attains a *unique global asymptotic maximum* Delta_3(24) = 23/48 at r = 24, while Weil-Weyl equidistribution yields exact Delta_k(r) and proves sup E[r_*] = +infinity; and (C) among coprime meromorphic curves (r > d), exactly four curves (4,3), (6,5), (8,3), (8,5) achieve 50% tame p-freeness with universal sub-half-factorial denominator collapse kappa(r, d) < 1/2 (kappa(4,3) = 3/8, kappa(6,5) = 25/96). Passing to the full g-dimensional Jacobian bundle H^0(C_r,d, Omega^1), we prove H_ord = {1}, H_all = {-1}, and union-delay density 1 - 1/phi(lcm(r, d)) -> 100%. Finally, we lift curved s = -2 flows to Spin^+(1,3) and Clifford lattices (proving a Spin-double-cover 2-adic shift law via [Cl_Z, Cl_Z] subseteq 2Cl_Z) and recast universal foliation integrality via the integral Faa di Bruno Hopf algebra. Core theorems are machine-checked in Lean 4 with zero sorry.

---

## Repository Structure

```text
superelliptic-cartier-delays-r24-jacobians-hopf/
├── paper/             # Compiled PDF (paper/main.pdf) and complete LaTeX sources
├── verification/      # Deterministic Python verification scripts + run_all.py
├── lean/              # Backing Lean 4 / Mathlib modules (zero sorry, zero custom axioms)
├── LICENSE            # GNU GPL v3.0 (repository and verification scripts)
└── LICENSE-PAPER.txt  # CC-BY-4.0 (manuscript PDF and LaTeX source)
```

### Building the Paper from LaTeX

```bash
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Reproducing Computational Verification

All computer-assisted and numerical checks reported in the paper are reproduced
deterministically by the bundled standalone Python suites:

- `verification/verify_formal_group_padic_foliation_denominators_elliptic_5d.py`
- `verification/verify_higher_s_hyperelliptic_cartier_delay_klein_x7_5d.py`
- `verification/verify_superelliptic_wr_cartier_delay_density_breaker_5d.py`
- `verification/verify_superelliptic_escape_hatches_pfree_jacobian_measures_5d.py`
- `verification/verify_clifford_tensor_relativity_noncomm_s_minus2_flows_5d.py`
- `verification/verify_tensor_shuffle_hopf_dwork_robba_higher_calculus_5d.py`

Run the full verification suite with:

```bash
python verification/run_all.py
```

(Requires Python 3.10+ with `mpmath`, `sympy`, and `numpy` as applicable.)

## Backing Lean 4 Modules

- `lean/Hyperops/Paper43DworkRobbaW1UniformizerFoliation5D.lean`
- `lean/Hyperops/Paper44UniformizerFoliationCartierDelay5D.lean`
- `lean/Hyperops/Paper47CliffordTensorShuffleHopf5D.lean`
- `lean/Hyperops/Paper49SuperellipticJacobianPisotADE5D.lean`

See [`lean/README.md`](lean/README.md) for instructions on building the complete
Lean 4 / Mathlib project at pinned commit `65939e6`.

---

## Licensing

- **Manuscript (`paper/main.pdf` and LaTeX sources):** Licensed under **CC-BY-4.0** (see [`LICENSE-PAPER.txt`](LICENSE-PAPER.txt)).
- **Companion Repository & Verification Code (`verification/`):** Licensed under **GNU GPL v3.0** (see [`LICENSE`](LICENSE)).
- **Lean 4 Modules (`lean/`):** Preserve upstream **Apache-2.0** headers for Mathlib4 compatibility (compatible with GPL-3.0).

---

## Citation

```bibtex
@misc{louderback2026_superelliptic_cartier_delays_r24_jacobians_hopf,
  author = {Louderback, Ethan},
  title  = {Universal Kummer-Orbit Cartier Delays, Superelliptic Class-Number and r = 24 Extremality Laws, Multi-Dimensional Jacobian Union-Delay, Spin-Double-Cover 2-Adic Flows, and Faa di Bruno Hopf Integrality},
  year   = {2026},
  month  = {dec},
  publisher = {Zenodo},
  doi    = {10.5281/zenodo.25768428},
  url    = {https://github.com/Elouderb/superelliptic-cartier-delays-r24-jacobians-hopf},
  note   = {Zenodo Preprint (DOI: 10.5281/zenodo.25768428); ORCID: 0009-0003-2902-7856}
}
```
