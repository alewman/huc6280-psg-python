<!-- SPDX-License-Identifier: MIT -->
# Status

Every rung, its command, its count, and the commit and date it was measured. Tier: `x-python`,
the specification of the HuC6280's PSG. Nothing here ran on a real console; the evidence for each
rule is tagged in `chip.py`, and the boards that pin the core judge it again (below).

## Rungs

| Rung | Command | Count | Measured |
| --- | --- | --- | --- |
| Lint | `.venv/bin/ruff check . && .venv/bin/ruff format --check .` (ruff 0.16.8) | clean | the extraction commit, 2026-12-08 |
| Unit tests, CPython 3.14 | `nice .venv/bin/pytest -q` | 22 passed | the extraction commit, 2026-12-08 |
| Unit tests, PyPy 3.11 | `PYPY_GC_NURSERY=1M nice .venv-pypy/bin/pytest -q` | 22 passed | the extraction commit, 2026-12-08 |
| Seeded faults | `TMPDIR=<on /data> nice .venv/bin/python -I scripts/seeded_faults.py --jobs 2` | **18/18 caught**, no equivalent mutants | the extraction commit, 2026-12-08 |
| The whole gate | `TMPDIR=<on /data> nice scripts/gate.sh` | all of the above | the extraction commit, 2026-12-08 |

The tests are pcengine-python's `tests/test_psg.py` (21, moved), two of them strengthened here so
that the seeded faults bite (the noise period's edges are now required to exist and be 128 steps
apart; the shift register's output sequence is compared, 80 shifts, with the 18-bit taps), and one
new (R0's bits 0-2 and R3's bits 0-3, manual 2.1).

## Downstream: the boards' gates on this core

pcengine-python repinned to this core on 2026-12-08 with its gates unchanged (its docs/status.md:
the quick suite and the step-for-step comparison against MAME's and Mednafen's chips).
pcfx-python's HuC6230 SoundBox drives it through its halfword ports (its docs/status.md,
milestone 5).

## Open

- Every disputed point (C13-C23 in pcengine-python's docs/m4-record.md) stays a class attribute
  with the manual's or pcetech's reading as the default; no hardware audio reference exists.
- pcfx-python's U10: whether the HuC6230's PSG differs from the HuC6280's in any detail.
