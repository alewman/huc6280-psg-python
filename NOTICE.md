<!-- SPDX-License-Identifier: MIT -->
# Third-party notices

huc6280-psg-python is MIT licensed (LICENSE). It was broken out of pcengine-python's `psg/`
package, with its history, on 2026-12-08; that package was written in pcengine-python's clean
rewrite of 2026-11-19 (pcengine-python docs/restart.md) and contains no code from the GPL and LGPL
emulators those documents cite (Mednafen, Beetle PCE, Mesen2, Geargrafx, the MiSTer core, MAME's
GPL files): they were run as closed boxes only, never read.

One small table has a permissively licensed origin:

- `src/huc6280_psg_python/chip.py`, the sixteen values of the optional `scale_table_quirk` volume
  table, are those of MAME's `src/devices/sound/c6280.cpp`, which is BSD-3-Clause, copyright
  Charles MacDonald. Redistribution of that file's material requires its notice: "Redistribution
  and use in source and binary forms, with or without modification, are permitted provided that
  the following conditions are met: 1. Redistributions of source code must retain the above
  copyright notice, this list of conditions and the following disclaimer. 2. Redistributions in
  binary form must reproduce the above copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials provided with the distribution. 3.
  Neither the name of the copyright holder nor the names of its contributors may be used to endorse
  or promote products derived from this software without specific prior written permission. THIS
  SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED
  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
  FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
  LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
  (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
  PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
  CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF
  THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."

Documents (facts, not code): Hudson's *HuC6280 PSG Manual*; Charles MacDonald's pcetech.txt
(sections 2.4 and 10); for the PC-FX's use of the chip, trap15's PC-FX pages (T15) as pcfx-python
cites them.
