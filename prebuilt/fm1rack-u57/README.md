# FM1 Rack update 57: install files (pre-release)

Built 1 Dec 2026 from this repo's `main` (commit `107e315`, update 57) with `firmware/tools/build_packages.sh`: fm1-base `2d8ed74`, pichenettes/eurorack `f4cfa76`, JieLi's Linux toolchain 20260730.1 and the hash-checked AC79 SDK files. Both computer checks ("all passed") and every fm1-base build check passed. **This exact build has not yet run on an FM-1.**

| File | What |
| --- | --- |
| `fm1rack-u57.fwsc` | The firmware package (identity FM-1_7800, USB name "FM1 RACK"), 611,496 B |
| `fm1rack-u57.fwsc.sha256` | Its SHA-256: `b4f8cc2dafea8418235675e1e990b31c4ddc01acd86f94f932c08deb263af453` |
| `install_fm1rack-u57.sh` | Mac / Linux install script: checks the SHA-256, fetches fm1-base's installer at `2d8ed74`, installs over USB MIDI |

The easiest way to install is the browser installer: https://joshcowley.github.io/MODFM1/install/ (Chrome or Edge).

Build size (update 57): image 571,532 B; static RAM 90,932 of 98,304 B; memory pool 334,864 of 344,064 B.
