# FM1 Rack update 66: install files (pre-release)

Built 1 Dec 2026 from this repo's `main` (update 66): fm1-base `2d8ed74`, pichenettes/eurorack, JieLi's Linux toolchain and the hash-checked AC79 SDK files. The sound-engine check (rack_host: all passed) and every simulator script (run_sims: 33 of 33, 1,305 checks) passed. **This exact build has not yet run on an FM-1.**

| File | What |
| --- | --- |
| `fm1rack-u66.fwsc` | The firmware package (identity FM-1_7800, USB name "FM1 RACK"), 611,496 B |
| `fm1rack-u66.fwsc.sha256` | Its SHA-256: `80ef9fe7b71c1c56eccfc14bbbaf957ccd145cf2302bbe61fe277b1d797ce6d4` |
| `install_fm1rack-u66.sh` | Mac / Linux install script: checks the SHA-256, fetches fm1-base's installer at `2d8ed74`, installs over USB MIDI |

The easiest way to install is the browser installer: https://joshcowley.github.io/MODFM1/install/ (Chrome or Edge).

Build size: image 577,972 of 581,564 B; static RAM 86,932 of 98,304 B; memory pool 334,864 of 344,064 B.

Earlier builds: [update 65](../fm1rack-u65/), [update 57](../fm1rack-u57/).
