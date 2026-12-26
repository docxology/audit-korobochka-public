#!/usr/bin/env python3
"""Wave-7 checks: dimension-6 operator examples and residual-gap arithmetic.

This script does not claim to construct a complete EFT basis. It demonstrates
that the paper's dimension-6 count is underdetermined by its stated rules:
with the paper's own field dimensions ([A]=[psi]=1 in natural units), several
mixed Lorentz- and phase-invariant dimension-6 monomials exist, including at
least one with no gradient. The claimed "7 monomials / 4 terms / 3 parameters"
is not reproducible from the artifact because no operator list or selection
rule set is provided.
"""

from __future__ import annotations

# (name, number of A fields, number of psi/psi* fields, number of derivatives,
#  derivative-free?, explanation)
EXAMPLES = [
    ("A^4 |psi|^2", 4, 2, 0,
     "mixed, Lorentz scalar, U(1)-neutral; no gradient"),
    ("F^2 |psi|^2", 2, 2, 2,
     "gauge-invariant bilinear; two derivatives on A"),
    ("A^2 (d psi)(d psi*)", 2, 2, 2,
     "the paper's own example; derivatives on both psi fields"),
    ("A_mu A_nu (d^mu psi)(d^nu psi*)", 2, 2, 2,
     "different Lorentz contraction of the same derivative content"),
    ("A^2 psi* Box psi + h.c.", 2, 2, 2,
     "second-derivative term; depends on total derivatives"),
    ("(d.A) A^2 |psi|^2", 3, 2, 1,
     "mixed scalar with one derivative on A"),
    ("i A^3 [psi* d_mu psi - psi d_mu psi*]", 3, 2, 1,
     "mixed scalar current term; one derivative on psi"),
    ("A_mu A^mu (psi* psi)^2", 2, 4, 0,
     "no gradient; quartic in psi (excluded if bilinear-in-psi rule is imposed)"),
]

PAPER_DIM_A = 1
PAPER_DIM_PSI = 1
PAPER_DIM_DERIV = 1


def paper_dimension(a: int, psi: int, d: int) -> int:
    return a * PAPER_DIM_A + psi * PAPER_DIM_PSI + d * PAPER_DIM_DERIV


def main() -> int:
    print("Paper convention: [A]=1, [psi]=1, [d]=1")
    dim6 = []
    for name, a, psi, d, note in EXAMPLES:
        dim = paper_dimension(a, psi, d)
        print(f"{dim:2d}  {name:<42} A={a} psi={psi} d={d}  {note}")
        if dim == 6:
            dim6.append(name)
    assert len(dim6) >= 6, dim6
    assert any("A^4" in n for n in dim6), dim6
    assert any("psi* Box psi" in n for n in dim6), dim6

    # Under the physically normalized field ([psi]=3/2), the one-psi
    # monomials the paper calls dimension 3 are 1+1+3/2 = 7/2; the two-psi
    # monomials it calls dimension 4 are 1+1+3 = 5. Repeat the key cases.
    print("\nNormalized convention: [A]=1, [psi]=3/2, [d]=1")
    for name, a, psi, d, note in [
        ("A^2 psi", 2, 1, 0, "paper's dimension-3 class"),
        ("A^2 |psi|^2", 2, 2, 0, "paper's dimension-4 class"),
        ("F^2 |psi|^2", 2, 2, 2, "would be dimension 7 after normalization"),
        ("A^2 (d psi)(d psi*)", 2, 2, 2, "would be dimension 7 after normalization"),
    ]:
        dim = a + psi * 1.5 + d
        print(f"{dim:4.1f}  {name:<28} {note}")

    print("\nRESULT: at least", len(dim6),
          "mixed dimension-6 examples under the paper's own counting;")
    print("at least one has no gradient. The claimed 7/4/3 count requires")
    print("an unpublished selection-rule list and cannot be reproduced.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
