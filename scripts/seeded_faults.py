#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# The fault table keeps each fault on one line, as the file it edits (E501 is off for scripts/).
"""Seeded one-line faults in the chip, each run through the unit tests.

A gate that cannot fail proves nothing (methodology, "Gates"). Each fault replaces one exact
fragment (it must occur once in its file) in a fresh copy of ``src/`` and ``tests/`` (fresh
timestamps), then runs the tests there; the fault is caught when they fail. A fault that changes
nothing observable is an equivalent mutant: listed with its reason, not counted. Downstream, the
boards' own gates (pcengine-python's referee comparisons, pcfx-python's SoundBox) see the chip
again.

    nice taskset -c 0-19,21-31 .venv/bin/python -I scripts/seeded_faults.py [--jobs 2] [--only N]
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = "src/huc6280_psg_python/"

# (name, file, old, new)
FAULTS = [
    ("select keeps four bits", "chip.py", "self.select = value & 7", "self.select = value & 15"),
    (
        "frequency high nibble not masked",
        "chip.py",
        "((value & 0x0F) << 8)",
        "((value & 0xFF) << 8)",
    ),
    (
        "frequency 0 is not 4096",
        "chip.py",
        "        frequency = channel.frequency or 4096\n",
        "        frequency = channel.frequency or 1\n",
    ),
    (
        "write data mode does not advance the address",
        "chip.py",
        "            channel.wave[channel.index] = value  # [mfr 2.1.5] write data mode\n            channel.index = (channel.index + 1) & 31",
        "            channel.wave[channel.index] = value  # [mfr 2.1.5] write data mode",
    ),
    (
        "DDA set does not reset the address",
        "chip.py",
        "            channel.index = 0  # [mfr 2.1.5] DDA: the address counter is reset",
        "            pass  # [mfr 2.1.5] DDA: the address counter is reset",
    ),
    (
        "DDA latch not loaded",
        "chip.py",
        "                channel.latch = value  # [mfr 2.1.7 (3)]",
        "                channel.latch = 0  # [mfr 2.1.7 (3)]",
    ),
    (
        "R1/R5 step 1.5 dB instead of 3",
        "chip.py",
        "        return 2 * (15 - nibble)",
        "        return 15 - nibble",
    ),
    (
        "left and right swapped",
        "chip.py",
        "        main = (self.balance >> (4 if side == 0 else 0)) & 0xF",
        "        main = (self.balance >> (0 if side == 0 else 4)) & 0xF",
    ),
    (
        "noise NF not complemented",
        "chip.py",
        "        nf = 0x1F - (self.channels[ch].noise_control & 0x1F)",
        "        nf = self.channels[ch].noise_control & 0x1F",
    ),
    (
        "noise register accepted on channel 4",
        "chip.py",
        "        elif reg == 7 and self.select >= 4:",
        "        elif reg == 7 and self.select >= 3:",
    ),
    (
        "noise tap 17 dropped",
        "chip.py",
        "NOISE_TAPS = (0, 1, 11, 12, 17)",
        "NOISE_TAPS = (0, 1, 11, 12)",
    ),
    (
        "LFO shift 1 per step",
        "chip.py",
        "            shift = ((self.lfo_control & 3) - 1) * 2  # 0, 2, 4 [mfr 2.1.10]",
        "            shift = (self.lfo_control & 3) - 1  # 0, 2, 4 [mfr 2.1.10]",
    ),
    (
        "LF TRG does not reset channel 2",
        "chip.py",
        "                self.channels[1].index = 0\n                self.channels[1].counter = self._period(1)\n",
        "                self.channels[1].counter = self._period(1)\n",
    ),
    (
        "key-on does not reload the counter",
        "chip.py",
        '            if self.keyon_mode == "reload":\n                channel.counter = self._period(ch)',
        '            if self.keyon_mode == "reload":\n                pass',
    ),
    (
        "writes land one step late",
        "chip.py",
        "        self.advance_to(mclk // PSG_CLOCK_DIVIDER)\n        self._write(",
        "        self.advance_to(mclk // PSG_CLOCK_DIVIDER + 1)\n        self._write(",
    ),
    (
        "an off channel sounds",
        "chip.py",
        "            if not channel.on:\n                sample = -1",
        "            if False:\n                sample = -1",
    ),
    (
        "silence threshold ignored",
        "chip.py",
        "10 ** (-1.5 * u / 20) if u < self.silent_units else 0.0",
        "10 ** (-1.5 * u / 20)",
    ),
    (
        "host-rate output not averaged over the step count",
        "chip.py",
        "            self._acc[0] += left * take",
        "            self._acc[0] += left",
    ),
]

EQUIVALENT: dict[str, str] = {}


def run_fault(index: int, fault: tuple[str, str, str, str], timeout: int):
    name, file, old, new = fault
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as work:
        work_path = Path(work)
        ignore = shutil.ignore_patterns("__pycache__")
        shutil.copytree(
            ROOT / "src", work_path / "src", ignore=ignore, copy_function=shutil.copyfile
        )
        shutil.copytree(
            ROOT / "tests", work_path / "tests", ignore=ignore, copy_function=shutil.copyfile
        )
        shutil.copy(ROOT / "pyproject.toml", work_path / "pyproject.toml")
        if file:
            target = work_path / PKG / file
            text = target.read_text()
            if text.count(old) != 1:
                return index, name, f"BAD FAULT: fragment found {text.count(old)} times"
            target.write_text(text.replace(old, new))
        command = [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"]
        env = {
            "PYTHONDONTWRITEBYTECODE": "1",
            "PATH": "/usr/bin:/bin",
            "PYPY_GC_NURSERY": "1M",
            "PYTHONPATH": str(work_path / "src"),  # the copy, ahead of the installed package
        }
        try:
            result = subprocess.run(
                command, cwd=work_path, capture_output=True, text=True, timeout=timeout, env=env
            )
        except subprocess.TimeoutExpired:
            return index, name, "caught (timeout)"
        if result.returncode == 0:
            return index, name, "MISSED"
        failed = [line for line in result.stdout.splitlines() if line.startswith("FAILED")]
        return (
            index,
            name,
            "caught: " + (failed[0][7:90] if failed else result.stdout[-80:].strip()),
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--only", type=int, action="append")
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()
    chosen = [(i, f) for i, f in enumerate(FAULTS, 1) if not args.only or i in args.only]
    # The unfaulted copy must pass, or every "caught" below means nothing.
    _, _, baseline = run_fault(0, ("baseline", "", "", ""), args.timeout)
    print(f" 0. baseline (no fault): {baseline}")
    if baseline != "MISSED":
        return 2
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = sorted(pool.map(lambda item: run_fault(*item, args.timeout), chosen))
    caught = missed = equivalent = 0
    for index, name, verdict in results:
        if name in EQUIVALENT and verdict == "MISSED":
            verdict = f"equivalent: {EQUIVALENT[name]}"
            equivalent += 1
        elif verdict.startswith("caught"):
            caught += 1
        else:
            missed += 1
        print(f"{index:2d}. {name}: {verdict}")
    print(f"caught {caught}/{caught + missed}; equivalent (not counted) {equivalent}")
    return 0 if missed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
