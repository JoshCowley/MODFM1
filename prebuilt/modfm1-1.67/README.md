# ModFM1 1.67: install files (pre-release)

The new factory bank of 50 (keys 1-8, plucks 9-16, bells and mallets 17-23, basses 24-31, pads 32-40, leads 41-45, textures 46-50) on the 1.66 firmware. Built 13 Dec 2026 with fm1-base `0a31f39`, so it works on **both FM-1 flash parts** (`0x856014` and `0xB36014`). Saved settings and user presets from the bank of 45 carry over.

To fit the bank in the flash slot, runs of preset settings on one module are now stored together (op 14 in `make_presets.py`): 3.3 KB less, and every factory preset's audition renders bit-identical to before the change.

| File | What |
| --- | --- |
| `fm1rack-1.67.fwsc` | The package, identity FM-1_78016700, with the update loader |
| `fm1rack-1.67.fwsc.sha256` | SHA-256 `23b14c44e1e57194e4f77fcd74de6bb72c97f96c30b34e6735343f0ff7d34fb8` |
| `install_modfm1-1.67.sh` | Mac / Linux install script (checks the SHA-256, installs with fm1-base's installer at `0a31f39`) |

Browser installer: https://joshcowley.github.io/MODFM1/install/ (Chrome or Edge).

Build size: image 579,012 of 581,564 B; static RAM 87,028 of 98,304 B; memory pool 334,864 of 344,064 B.

**Not yet run on an FM-1.** Checked on a computer: fm1-base's build checks, rack_host (all passed) and all 33 simulator scripts (1,305 checks).

Earlier: [1.66](../modfm1-1.66/).
