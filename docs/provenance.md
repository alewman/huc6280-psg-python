<!-- SPDX-License-Identifier: MIT -->
# Provenance

**Where the code came from.** Every line of `src/huc6280_psg_python/` was pcengine-python's
`src/pcengine_python/psg/` until 2026-12-08, moved here with its history by `git filter-repo` (the
two commits that touched those paths: pcengine-python's history reset and its SPDX headers; then
this repository's own commits). That package was rewritten clean on 2026-11-19 and audited
(pcengine-python docs/provenance.md, the `psg/chip.py` rows: **clean**, with the BSD-3 notice for
the optional `scale_table_quirk` table). `tests/test_psg.py` is pcengine-python's
`tests/test_psg.py`, moved the same way.

**What changed in the move:** the imports, the package docstring, and the comments that named
pcengine-python's documents and scripts by relative path now name pcengine-python. No rule
changed. The PC-FX needs no option: its SoundBox's PSG runs at the same master clock / 6
(pcfx-python's U10, HYPOTHESIS) and the board maps its halfword ports onto the register numbers.

**Sources and their licences**: NOTICE.md. Closed boxes (MAME's c6280 and Mednafen's PSG compiled
as referees from emu-tools-gpl, Beetle PCE, Mesen2) were run by pcengine-python as detectors,
never read (charter, licences point 3).

## Author respect

Kept apart from licence (charter, licences point 8). pcengine-python's audit of 2026-11-26 found no
fact from a set-aside lineage in the PSG.
