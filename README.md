<!-- SPDX-License-Identifier: MIT -->
# huc6280-psg-python

> **Lineage:** **huc6280-psg-python** · pinned by pcengine-python (and through it
> supergrafx-python, pcenginecd-python) and pcfx-python · fixes start here and flow down by
> repins · [family charter](https://github.com/alewman/emulator-lineage/blob/main/docs/charter.md)

A readable, pure-Python model of the **HuC6280's programmable sound generator**: six 32-entry
wavetable channels, noise on the last two, the LFO (channel 2 modulating channel 1), direct D/A
(DDA), per-channel and main balance. Tier `x-python`: the specification.

It was written inside pcengine-python (its `psg/` package, behind import-boundary tests) and
**broken out with its history on 2026-12-08**, when the second board that needs it arrived:
pcfx-python, whose HuC6230 "SoundBox" contains the same generator (T15: "Very similar to PSG in
PC-Engine"; MAME 0.285's device tree lists a "HuC6280 PSG @ 3.57 MHz" inside the HuC6230; the
family rule that a chip a second board needs becomes its own core). The model's behaviour is
unchanged by the move: pcengine-python's gates read the same before and after (its
docs/status.md).

## What a board supplies

```python
from huc6280_psg_python import Psg, VARIANTS

psg = Psg(rate_hz=44100.0)
psg.write(reg, value, mclk)  # reg 0-9 (the low four bits of the offset), master-clock time
samples = psg.take_samples(mclk)  # [(left, right)] at rate_hz since the last call
psg.listeners.append(fn)  # fn(steps, [(sample, units_left, units_right)] x 6): the step stream
```

One step is one PSG clock, the master clock / 6 (3.58 MHz on both boards: 21.47727 MHz / 6). The
PC Engine's board maps its ports $0800-$0BFF onto `reg`; the PC-FX's SoundBox maps its halfword
ports 100h-112h. The points on which the manual is silent are class attributes (C13-C23 in
pcengine-python's docs/m4-record.md), and `VARIANTS` sets them the way MAME's or Mednafen's chip
does, for the referee comparisons.

## How it is proven

`TMPDIR=<a folder on /data> nice scripts/gate.sh`: ruff, the unit tests on CPython and PyPy (the
manual's and pcetech's rules, moved from pcengine-python), and the seeded faults (each one-line
fault caught). The counts and the commit they were measured at are in
[docs/status.md](docs/status.md). The chip is judged again by pcengine-python's referee
comparisons (step for step against MAME's and Mednafen's chips compiled as closed boxes, five
games) and by pcfx-python's SoundBox. There is no hardware audio reference: every output is
provisional, tier 5, and "matches the referees" is not "matches the hardware".

## Licence

MIT (LICENSE). Notices for what informed it: [NOTICE.md](NOTICE.md); provenance:
[docs/provenance.md](docs/provenance.md).
