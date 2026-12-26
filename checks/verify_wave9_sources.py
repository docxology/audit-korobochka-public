#!/usr/bin/env python3
"""Wave-9 structural and public-claim closure checks.

Checks:
- the structural inventories (256 equations, 76 sections, 22 public claims);
- the 8/e^7 numerical coincidence and its ln(8/alpha) ~= 7 explanation;
- that paper-body bracket citations stay within [1,82] and equation references
  stay within 1..256.
No network access is required.
"""

from __future__ import annotations

import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALPHA_CODATA = 0.0072973525643


def count_equation_rows() -> int:
    text = (ROOT / "EQUATION_CROSSWALK.md").read_text()
    block = text.split("## Complete table — equations 1–256", 1)[1]
    nums = []
    for line in block.splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*\d+\s*\|", line)
        if m:
            nums.append(int(m.group(1)))
    assert len(nums) == 256, len(nums)
    assert sorted(nums) == list(range(1, 257)), "equation numbering mismatch"
    return len(nums)


def count_section_rows() -> int:
    text = (ROOT / "SECTION_CROSSWALK.md").read_text()
    block = text.split("## Complete crosswalk", 1)[1]
    count = 0
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        first = line.strip().strip("|").split("|", 1)[0].strip()
        if first in ("§ / App.", "") or set(first) <= set("-: "):
            continue
        count += 1
    assert count == 76, count
    return count


def count_claim_rows() -> int:
    text = (ROOT / "sources/cirnosad-claims.md").read_text()
    ids = sorted(set(re.findall(r"^\|\s*(C-\d{2})\s*\|", text, re.M)))
    assert len(ids) == 22, ids
    return len(ids)


def citation_and_equation_bounds() -> tuple[int, int] | None:
    path = ROOT / "sources/zenodo-18109461-layout.txt"
    if not path.exists():
        return None
    text = path.read_text(errors="replace")
    refs = set()
    for m in re.finditer(r"\[([0-9, ]{1,40})\]", text):
        refs.update(int(x) for x in re.findall(r"\d+", m.group(1)))
    eq_refs = set()
    for m in re.finditer(r"(?:Eq\.?|Eqs\.?|equation|Equation)\s*\(?(\d{1,3})\)?",
                         text, re.I):
        eq_refs.add(int(m.group(1)))
    assert refs and max(refs) <= 82, sorted(refs)[-5:]
    assert eq_refs and max(eq_refs) <= 256, sorted(eq_refs)[-5:]
    return max(refs), max(eq_refs)


def main() -> int:
    e = math.e
    approx = 8.0 / (e ** 7)
    rel = (approx - ALPHA_CODATA) / ALPHA_CODATA * 100.0
    log_val = math.log(8.0 / ALPHA_CODATA)
    assert abs(rel + 0.0314749746) < 1e-6, rel
    assert abs(log_val - 6.999685) < 1e-5, log_val

    neq = count_equation_rows()
    nsec = count_section_rows()
    nclaim = count_claim_rows()
    bounds = citation_and_equation_bounds()
    print(f"equations={neq} sections={nsec} claims={nclaim}")
    if bounds is None:
        print("paper_text=absent (raw capture not redistributed in public copy)")
    else:
        print(f"max_bracket_ref={bounds[0]} max_equation_ref={bounds[1]}")
    print(f"8/e^7={approx:.12f} relative_error={rel:.8f}% ln(8/alpha)={log_val:.6f}")
    print("WAVE9 CHECKS OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
