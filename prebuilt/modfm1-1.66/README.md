# ModFM1 1.66 (FM1 Rack update 66): install files (pre-release)

Built 2 Dec 2026 with fm1-base `0a31f39` (29 Nov 2026), which accepts **both FM-1 flash parts**: the Puya P25Q80 (JEDEC `0x856014`) and the UC25HQ80 (`0xB36014`) in units sold since autumn 2026. Earlier packages were built on fm1-base `2d8ed74`, which only knew `0x856014`: on a newer FM-1 their saves stayed in RAM ("flash error") and they refused updates. This build also gets fm1-base's setup for the newer units' screen panel. The sound and features are unchanged from the previous release.

| File | What |
| --- | --- |
| `fm1rack-1.66.fwsc` | The package, identity FM-1_78016600, with the update loader |
| `fm1rack-1.66.fwsc.sha256` | SHA-256 `64ff04873c0c2495fecda1f78e2232cc05317a2f458846eaddbead46a4f84bb7` |
| `install_modfm1-1.66.sh` | Mac / Linux install script (checks the SHA-256, installs with fm1-base's installer at `0a31f39`) |

Browser installer: https://joshcowley.github.io/MODFM1/install/ (Chrome or Edge).

**Not yet run on an FM-1** (old or new flash). Built and checked on a computer: fm1-base's build checks pass.
