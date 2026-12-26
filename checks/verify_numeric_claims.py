#!/usr/bin/env python3
"""Independent checks for numerical claims in Zenodo 18109461 and @cirnosad.

Run: python3 checks/verify_numeric_claims.py
Pure standard library; no network, no repository writes.
"""

from __future__ import annotations

import json
import math


# CODATA 2022 recommended values used by the paper (Table 2, p. 85).
C = 299_792_458.0
H = 6.626_070_15e-34
HBAR = H / (2 * math.pi)
ME = 9.109_383_7139e-31
E_CHARGE = 1.602_176_634e-19
EPS0 = 8.854_187_8128e-12
MU0 = 1.256_637_06212e-6
ALPHA_CODATA = 7.297_352_5643e-3  # 1/137.035999177...
H_EV_S = 4.135_667_696e-15


def solve_fine_structure_equation(alpha_core: float) -> float:
    """Solve 1 = 8*pi*alpha*(ln(8/alpha) - alpha_core) for the physical root.

    f(alpha) is positive at very small alpha (alpha*ln(1/alpha) -> 0) and
    eventually rises/falls depending on alpha_core; the branch near alpha ~ 1e-2
    is bracketed on [1e-6, 0.5] for alpha_core in [1.5, 2.0].
    """

    def f(a: float) -> float:
        return 8.0 * math.pi * a * (math.log(8.0 / a) - alpha_core) - 1.0

    lo, hi = 1e-6, 0.5
    if f(lo) * f(hi) > 0:
        raise ValueError(f"root not bracketed for alpha_core={alpha_core}")
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0


def compton_frequency_ehz() -> float:
    """f0 = m_e c^2 / h in exahertz (paper Table 2)."""
    return ME * C * C / H / 1e18


def table1_extract(f_ehz: float, fp_ehz: float, theta_deg: float) -> float:
    """Eq. (236) solved for f0 in EHz: f0 = (1-cos theta)/(1/f' - 1/f)."""
    cos_t = math.cos(math.radians(theta_deg))
    return (1.0 - cos_t) / (1.0 / fp_ehz - 1.0 / f_ehz)


def main() -> None:
    out: dict[str, object] = {}

    # 1. Alpha formula from X root (17 Dec 2025) / paper Eq. (254)-(257).
    roots = {}
    for ac in (1.5, 1.615, 1.75, 2.0):
        a = solve_fine_structure_equation(ac)
        roots[str(ac)] = {
            "alpha": a,
            "inverse_alpha": 1.0 / a,
            "relative_error_vs_CODATA": (a - ALPHA_CODATA) / ALPHA_CODATA,
        }
    out["fine_structure_roots"] = roots

    # Eq. (254) with beta=1, kappa=1, gamma=2, delta=1.615 (paper Eq. 255).
    a_codata = ALPHA_CODATA
    delta = 1.615
    gamma = 2.0
    mass_ratio = (gamma**2 / 1.0) * 2.0 * math.pi * a_codata * (
        math.log(8.0 / (1.0 * a_codata)) - delta
    )
    out["paper_eq254_mass_ratio"] = {
        "inputs": {"beta": 1.0, "kappa": 1.0, "gamma": 2.0, "delta": delta},
        "mpred_over_m": mass_ratio,
        "percent": 100.0 * mass_ratio,
    }

    # 2. 8/e^7 approximation.
    approx = 8.0 / math.e**7
    out["8_over_e7"] = {
        "value": approx,
        "inverse": 1.0 / approx,
        "relative_error_vs_CODATA": (approx - ALPHA_CODATA) / ALPHA_CODATA,
        "percent_error": 100.0 * (approx - ALPHA_CODATA) / ALPHA_CODATA,
    }

    # 3. Compton rest frequency (paper Table 2) and Table 1 extraction.
    f0 = compton_frequency_ehz()
    out["compton_rest_frequency_EHz"] = {
        "computed": f0,
        "paper_Table2": 123.559,
        "omega_rad_per_s": 2 * math.pi * f0 * 1e18,
        "lambda_C_m": H / (ME * C),
        "reduced_Compton_m": HBAR / (ME * C),
        "classical_electron_radius_m": E_CHARGE**2
        / (4 * math.pi * EPS0 * ME * C**2),
    }
    # Paper source energies implied by f (E = h f): Cs-137 160.07 EHz, Tl-208 632.06 EHz.
    for name, f_ehz in (("Cs-137", 160.07), ("Tl-208", 632.06)):
        energy_kev = f_ehz * 1e18 * H / (E_CHARGE * 1e3)
        out.setdefault("paper_table1_source_energies_keV", {})[name] = energy_kev
    # Common gamma lines for comparison.
    for name, energy_kev in (("Cs-137_661.657", 661.657), ("Tl-208_2614.511", 2614.511)):
        out.setdefault("common_line_frequencies_EHz", {})[name] = (
            energy_kev * 1e3 * E_CHARGE / H / 1e18
        )

    rows = [
        {"source": "Cs-137", "f_EHz": 160.07, "fp_EHz": 69.28, "theta_deg": 90.0},
        {"source": "Cs-137", "f_EHz": 160.07, "fp_EHz": 55.73, "theta_deg": 120.0},
        {"source": "Tl-208", "f_EHz": 632.06, "fp_EHz": 55.13, "theta_deg": 180.0},
    ]
    vals = []
    row_out = []
    for row in rows:
        val = table1_extract(row["f_EHz"], row["fp_EHz"], row["theta_deg"])
        vals.append(val)
        row_out.append({**row, "f0_EHz": val})
    mean = sum(vals) / len(vals)
    sample_sd = math.sqrt(sum((x - mean) ** 2 for x in vals) / (len(vals) - 1))
    pop_sd = math.sqrt(sum((x - mean) ** 2 for x in vals) / len(vals))
    out["table1_extraction"] = {
        "rows": row_out,
        "mean_EHz": mean,
        "sample_sd_EHz": sample_sd,
        "population_sd_EHz": pop_sd,
        "paper_mean_pm": "123.7 +/- 3.9 EHz",
        "relative_diff_mean_vs_CODATA": (mean - f0) / f0,
    }

    # 4. Standard Rydberg identity (paper Eq. 198), with g1 = 2e/hbar and chi = hbar.
    # Eq. (198) has dimensions 1/length (Rydberg wavenumber), not Hz.
    g1 = 2.0 * E_CHARGE / HBAR
    r_inf_computed = ME * E_CHARGE**2 * g1**2 / (
        256.0 * math.pi**3 * EPS0**2 * C * HBAR
    )
    r_inf_codata = 10_973_731.568_160  # CODATA R_infinity, m^-1
    out["rydberg_eq198_per_m"] = {
        "computed": r_inf_computed,
        "CODATA_R_inf_per_m": r_inf_codata,
        "relative_error": (r_inf_computed - r_inf_codata) / r_inf_codata,
    }

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
