# SPDX-License-Identifier: MIT
"""The HuC6280's PSG, as a core: six wavetable channels, noise, LFO and DDA.

Broken out of pcengine-python's `psg/` package with its history on 2026-12-08, when the second
board that needs it arrived: pcfx-python, whose HuC6230 SoundBox contains the same generator
(T15: "Very similar to PSG in PC-Engine"; MAME 0.285's device tree lists a "HuC6280 PSG" inside
the HuC6230). `Psg` is the six-channel generator (chip.py): register writes with master-clock
times, an event-driven step stream for the reference comparisons, and a host-rate box-averaged
output. Provisional, tier 5: no hardware audio reference exists (pcengine-python's
docs/m4-record.md).
"""

from huc6280_psg_python.chip import VARIANTS, Channel, Psg

__all__ = ["VARIANTS", "Channel", "Psg"]
