<p align="center">
  <a href="assets/logo.svg"><img src="assets/logo.svg" alt="ModFM1" width="560"></a>
</p>

<p align="center"><b>A modular synth voice for the M-VAVE FM-1: patch Mutable Instruments modules together and play them from the keys.</b></p>

<p align="center">GPL-3.0 · built on <a href="https://github.com/charlesvestal/fm1-base">fm1-base</a> and Felucca by Leo Kuroshita / Hügelton Instruments · sound modules from Émilie Gillet's open-source Mutable Instruments code</p>

<p align="center">
  <a href="https://joshcowley.github.io/MODFM1/install/"><b>Install from your browser</b></a> ·
  <a href="https://joshcowley.github.io/MODFM1/">Project page</a> ·
  <a href="https://joshcowley.github.io/MODFM1/manual/fm1.html">Manual</a> ·
  <a href="https://joshcowley.github.io/MODFM1/play/">Browser prototype</a> ·
  <a href="prebuilt/modfm1-1.67/">Firmware files</a> ·
  <a href="https://github.com/JoshCowley/MODFM1/issues">Report a bug</a>
</p>

FM1 Rack turns the FM-1 into **a small modular synthesizer**: each sound is a chain of real Mutable Instruments module code (**Plaits** with 24 models or **Braids** with 47 shapes as the source, **Rings** or a multimode filter as the shaper, two modulator slots from **Peaks, Tides, Grids** and a Maths-style **FUNC**, two effect slots of delay, reverb or chorus, and an amp), patched with a **12-route modulation matrix**, three LFOs and a four-lane **modulation sequencer**, and played through **four knobs each preset sets up** (up to 8 targets a knob). A **second oscillator per voice**, **LEARN** (turn a knob to link it), 16-step **UNDO**, up to **six voices across both processor cores**, **50 factory presets, each with its own four named knobs,** and **15 named user slots**, a master **EQ and compressor**, **13 tunings**, and **USB audio in and out**. For playing: **scale chords**, a **STYLE** engine that plays **chords, a bass line and an arpeggio on three MIDI channels** (to the FM-1's own sound, to your other synths, or both), **RHYTHM** ring generators, an arpeggiator with a Turing mode, and an eight-bank, 64-step sequencer with a song mode.

> **ModFM1** is the new name for FM1 Rack. **1.66 and later work on newer FM-1s too** (the UC25HQ80 flash, `0xB36014`): see the compatibility table.
>
> **Status: release 1.67, pre-release.** The sound engine and menus have been played on the author's FM-1; later screens and features were tested in fm1-base's computer simulator, and this 1.67 build has been checked on a computer only (all 33 simulator scripts and the sound-engine checks pass). Update 65 brings over the look, knob layer and bank design of its sister firmware, **[FM1 Phase 2](https://github.com/JoshCowley/FM1-Phase-2)**, which also has a drum track with a kick sidechain and the JAM perform mode. Please [open an issue](https://github.com/JoshCowley/MODFM1/issues) with anything you find.

## Contents

1. [Why FM1 Rack: a synth, not a groovebox](#why-fm1-rack-a-synth-not-a-groovebox)
2. [What's new](#whats-new)
3. [Screenshots](#screenshots)
4. [Features](#features)
5. [Install](#install)
6. [Your first sound in 60 seconds](#your-first-sound-in-60-seconds)
7. [The controls](#the-controls)
8. [MIDI and USB audio](#midi-and-usb-audio)
9. [The browser prototype](#the-browser-prototype)
10. [Compatibility](#compatibility)
11. [Troubleshooting](#troubleshooting)
12. [Specifications](#specifications)
13. [Building](#building)
14. [Contributing](#contributing)
15. [Credits and thanks](#credits-and-thanks)
16. [Licence](#licence)

## Why FM1 Rack: a synth, not a groovebox

Most custom firmware for the FM-1 turns it into a **groovebox**: several tracks, a drum machine, patterns and songs (SLOOP, Clipper, Groove OS, Hortator, GR!MM, Melodee and others do this well). FM1 Rack goes the other way. It spends the FM-1's processor, memory and screen on **one deep, editable voice**, built the way a Eurorack synth is built:

- **You choose the modules.** Each slot takes a different module, and each module shows all of its controls, hidden settings included (Braids' AD envelope, Plaits' envelope amounts and AUX output, Rings' exciter).
- **You patch them.** Twelve matrix routes, each with a via source that scales it, two direct targets per LFO, MSEQ lanes, and LEARN for linking by ear.
- **You play it like an instrument.** Four macros per preset, velocity to level and tone, chords and arpeggios, and an external-synth "band" from one hand.
- **You see it.** Every module page has a live picture of what that module is doing, in its own colour.

## What's new

| Update | What changed |
| --- | --- |
| **1.67** | **A new factory bank of 50** (Plaits, Braids and Rings, every sound new): keys 1–8, plucks 9–16, bells and mallets 17–23, basses 24–31, pads 32–40, leads 41–45, textures 46–50. Settings and user presets from the bank of 45 carry over. |
| **66** | Preset fixes: KOTO and SYMPATHY tuned (Rings sat about a third of a semitone sharp), FM GLASS gets a low-pass so its first knob audibly brightens it, GAMELAN's BEAT knob deepened, FM GLASS's WIDTH knob widened. |
| **65** | **A new look and a new bank** (from FM1 Phase 2): HOME shows the signal path with moving module icons, every module page has its own picture and colour, read-outs are sliders. A **knob layer**: each preset sets what its four knobs move (up to 8 targets a knob, each with its own range and curve) and names them. **45 new factory presets**: keys 1–8, plucks 9–16, bells 17–23, basses 24–30, pads 31–35, leads 36–39, textures 40–45. **15 user slots** (was 64); saved presets still load. |
| **64** | Menus regrouped: tap a button again for the next page of its group; SELECT turns the pages inside. |
| **63** | Note fixes: keys never go silent after SEL / ARP taps, mono remembers held keys, lost note-offs are recovered. |
| **58–62** | No crackles while settings save; tight MIDI clock in; clean USB recording on heavy presets; room made in memory with no change of sound. |
| **57** | **USB audio in and out**: record the FM-1 straight into a computer or phone, and play the computer through it. |
| **55–56** | **DAYLIGHT** mode for reading the screen in the sun; two taps on GLO switch it. |
| **50–54** | A refined look from A/B listening and viewing rounds: sliders in place of dials that trace the live output, IBM Plex type, pictures straight on the page. |
| **48–49** | **RHYTHM**: Euclidean ring generators for the bass, chord and arp layers. |
| **46–47, 52** | Bass and lead presets reworked; ten genre classics (house, drum and bass, ambient); 77 presets in all. |
| **36–43** | Chords and arp on the FM-1 and sent; the sequencer's lasso, copy and paste, dynamics and articulations; click track and count-in; humanise and strum. |

The full history is in the commit log and [`firmware/fm1/rack/README.md`](firmware/fm1/rack/README.md).

## Screenshots

Screens from the FM-1's own display code, captured in the computer simulator (240 × 240, shown at 1:1).

| | | |
| :---: | :---: | :---: |
| <img src="web/manual/img/fm1-home.png" width="240" alt="HOME"><br>**HOME**: the chain and the four macros | <img src="web/manual/img/fm1-matrix.png" width="240" alt="MATRIX"><br>**MATRIX**: 12 routes with a via | <img src="web/manual/img/fm1-style.png" width="240" alt="STYLE"><br>**STYLE**: chords, bass and arp on three channels |
| <img src="web/manual/img/fm1-rhythm.png" width="240" alt="RHYTHM"><br>**RHYTHM**: Euclidean rings | <img src="web/manual/img/fm1-func.png" width="240" alt="FUNC"><br>**FUNC**: Maths-style slopes and a mixer | <img src="web/manual/img/fm1-daylight.png" width="240" alt="DAYLIGHT"><br>**DAYLIGHT**: for the sun |

## Features

### The rack

| Slot | Choices |
| --- | --- |
| **SRC** (source) | **Plaits** (24 models: virtual analog, phase distortion, FM, wavetables, chords, speech, swarm, noise, particles, modal and string physics, drums) or **Braids** (47 shapes: saws, triple and swarm oscillators, sync, vowels, plucked, bowed and blown models, crushed and noisy shapes) |
| **OSC** | A second oscillator per voice, with a mixer |
| **SHP** (shaper) | **Rings** (STRING, FM VOICE, STR+VERB), the **filter** (LP, BP, HP, LP24, notch, peak; its own ADSR, drive, saturation, audio-rate FM) or empty |
| **MOD A, MOD B** | **Peaks**, **Tides**, **Grids**, **FUNC** (two slopes, two inputs and a mixer, after Make Noise's Maths), or empty |
| **FX 1, FX 2** | **Delay** (ping-pong, mono, tape; tempo-synced; ducking), **reverb** (plate, hall, shimmer; ducking), **chorus** (chorus, flanger, vibrato) |
| **AMP** | Envelopes with delay, hold and curves; pitch envelope; voice modes (poly, mono, legato, unison) |
| **MASTER** | Low, mid and high EQ and a compressor over every preset |

Change a module with ALGORITHM on its page; FM1 Rack lays the memory out again and tells you how many voices fit.

### Modulation

- **Matrix**: 12 routes with an amount and a **via**, shown by route or **by target**.
- **Sources**: the four macros, velocity, key, random, the amp and mod envelopes, MOD A and MOD B's two outputs each, **three LFOs** (six shapes, tempo sync, fade, phase, polarity, one-shot, two direct targets each), **MSEQ** (four 16-step lanes with drawn shapes).
- **Each module's MOD page** lists the routes into it, so you edit modulation where it lands.
- **LEARN**: hold SEL and EDIT, turn ALGORITHM to choose a source, then turn any parameter: the route is made and how far you turned is the amount.
- **UNDO**: hold EDIT to step back through 16 changes.

### Chords, bass and arpeggio

- **SEL**: scale, root, chord type and voicing on one page; quantise; a chord zone on the lowest keys and a bass zone; strum and humanise.
- **STYLE**: hold a chord and get **chord voicings on one MIDI channel, a bass line on a second and an arpeggio on a third**, in style-based rhythms (house and more). Each layer plays the FM-1's sound, sends MIDI, or both: two taps on SEL or ARP switch the FM-1's sound, three taps the send. Use the FM-1 as the brain of a small rig while it plays its own part.
- **RHYTHM**: Euclidean rings (hits, steps, rotate, links, chance, mutate) for the bass, chord and arp.
- **Arpeggiator** with HOLD and a Turing-machine mode.
- **13 tunings**: equal, just, Pythagorean, meantone, Werckmeister III, Kirnberger III, rast, bayati, slendro, pelog, 19-, 24- and 31-EDO.

### The sequencer

Eight banks (A–H) of up to 64 steps, each step holding up to six notes with their own length, dynamics and articulation, plus ratchet, nudge, slide, chance and fill conditions. A piano roll, step entry and live recording with count-in and a click track, spice and generator tools, a 16-row song with transpose, a step layer on the white keys, and a lasso for editing notes as a group.

There is no drum track in FM1 Rack. For rhythm, Grids gives drum-pattern triggers as a modulator and Plaits has drum models; FM1 Phase 2 has a full drum track.

### Memory and the processor

50 factory presets plus INIT and 15 named user slots with categories, a library to browse, copy, rename and delete, and the sequencer saved on demand. Voices are shared across both cores; if the processor runs out, a voice is shed (SHED on the status strip) rather than the sound breaking up, and the CPU and memory are always on screen.

## Install

> Custom firmware is installed **at your own risk**. FM1 Rack is not affiliated with or endorsed by M-VAVE, Mutable Instruments or Hügelton Instruments. You can always go back to the official firmware (below).

### From the browser (recommended: Mac, Windows, Linux or ChromeOS)

1. Connect the FM-1 **directly** to your computer with a **USB data cable** (no hub), and switch it on. Close any DAW or browser tab that uses MIDI.
2. Open **[joshcowley.github.io/MODFM1/install](https://joshcowley.github.io/MODFM1/install/)** in **Chrome or Edge** and allow MIDI when asked.
3. Press **Install** and keep the cable in until it says it's done.

The installer is fm1-base's open-source web installer; it checks the package's identity before writing, and has a **Back to the stock firmware** section.

### Other ways

- **Mac / Linux script**: [`prebuilt/modfm1-1.67/install_modfm1-1.67.sh`](prebuilt/modfm1-1.67/install_modfm1-1.67.sh) checks the package's SHA-256, fetches fm1-base's installer at a fixed version and installs over USB MIDI.
- **By hand**: `python3 fm1-base/tools/fm1_install.py fm1rack-1.67.fwsc` (needs `pip install mido python-rtmidi`).
- **Any FM-1 installer that takes a `.fwsc`**: [`prebuilt/modfm1-1.67/fm1rack-1.67.fwsc`](prebuilt/modfm1-1.67/fm1rack-1.67.fwsc).

### Going back

- **To the official firmware**: the installer page's *Back to the stock firmware* section, or M-VAVE's updater, **M-UPGRADE** (m-vave.com → Downloads → PC Software).
- **To FM1 Phase 2** or another custom firmware: install it over FM1 Rack the same way.

### Rescue

- After two failed starts the FM-1 comes up in a **safe mode** (USB on, no audio) that accepts an install: run the installer again.
- After four, the chip's own update mode takes over, and M-UPGRADE can restore the official firmware.
- An interrupted install: plug straight in, close other MIDI apps, and install again.

## Your first sound in 60 seconds

1. Turn **PRESET**; **ALGORITHM** jumps a category (basses, leads, pads, keys, textures).
2. Play, then turn **K1–K4**: each macro starts in the middle, where the preset sounds as designed.
3. Press **EDIT** to see the source module, **ENV** for the envelopes and shaper, **LFO** for modulation, **FX** for the effects.
4. On a module page, turn **ALGORITHM** to swap the module, and press the slot's button to load it.
5. Hold **SEL** and **EDIT**, turn a parameter's knob: you've patched a macro to it.
6. Tap **SEL** and play a chord; open **STYLE** and hold a chord for chords, bass and arpeggio.
7. Press **SAVE** twice to keep it.

## The controls

| Control | What it does |
| --- | --- |
| **PRESET** | Presets: factory, then yours |
| **ALGORITHM** | Jump a category on HOME; the module picker on a module page |
| **SELECT** | Voices on HOME; turns pages and rows elsewhere |
| **K1–K4** | Macros on HOME; the page's four parameters elsewhere |
| **HOME** | HOME; tap again for RACK, an overview of every slot |
| **EDIT** | The source, then OSC; hold for **UNDO**; with SEL, **LEARN** |
| **ENV** | AMP, then the shaper |
| **LFO** | MOD A, MOD B, the LFOs, MSEQ; two quick taps for the **MATRIX** |
| **FX** | FX 1, FX 2; hold-let-go-tap to switch an effect off or on |
| **SEL / ARP** | Chords and scales / the arpeggiator; two taps: the FM-1's sound on or off; three taps: the send |
| **SEQ** | The sequencer; hold for the step layer |
| **GLO** | Global settings; two taps for DAYLIGHT |
| **SAVE**, **PLAY**, **REC**, **OCT− / OCT+** | Save, transport, recording, octave |

## MIDI and USB audio

- **In** (USB or TRS): notes, pitch bend, sustain, program change (optional), CC 20–23 for the macros, all-notes-off, clock with start and stop.
- **Out** (USB): chords on CHORD CH, arpeggio on ARP CH, the STYLE bass on BASS CH, the sequencer on OUT CH, clock, and optionally the macros as CCs.
- **USB audio**: the FM-1 appears as an audio device ("FM1 RACK"), recordable with no driver, and the computer can play through it.

## The browser prototype

[`web/`](web/) holds FM1 Rack 1.9.2, the browser version the firmware grew from: the same module code compiled to WebAssembly, with a larger module set (Elements, Warps, Clouds, Marbles, Tides 2), Web MIDI and its own [manual](https://joshcowley.github.io/MODFM1/manual/). Play it at **[joshcowley.github.io/MODFM1/play](https://joshcowley.github.io/MODFM1/play/)** (Chrome, Edge, Firefox or Safari; MIDI in Chrome and Edge), or serve the `web` folder locally with `python3 -m http.server 8000`. Keys: `Z`–`/` and `Q`–`O` play notes, `-` and `=` shift the octave, `Space` starts and stops the sequencer.

## Compatibility

| | |
| --- | --- |
| **Device** | M-VAVE FM-1, original and newer units |
| **Flash chip** | Both: the original Puya P25Q80 (`0x856014`) and the UC25HQ80 (`0xB36014`) in FM-1s sold since autumn 2026. Builds before 1.66 only knew the first: on a newer FM-1 their saves stayed in RAM and they refused updates |
| **Installer browser** | Chrome or Edge (desktop) on macOS, Windows, Linux or ChromeOS |
| **Not supported** | Safari and Firefox for installing (no Web MIDI SysEx), USB hubs during an install, charge-only cables |

## Troubleshooting

**The installer doesn't find the FM-1.** Use a data cable, plug straight in, close DAWs and other MIDI tabs, allow MIDI, and reload. If it runs another custom firmware under another name, pick it from the installer's "Is the FM-1 under another name?" list.

**SHED or crackles on a heavy preset.** Lower the voices with SELECT on HOME, or switch an effect off (hold FX, let go, tap). Plaits voices, Rings and the reverb cost the most.

**NO ROOM when loading a module.** That combination doesn't fit in memory: shorten the delay, choose a lighter module, or lower the voices.

**A preset is muted with TOO HEAVY FOR FM-1.** It doesn't fit even at one voice; choose another.

## Specifications

| | |
| --- | --- |
| **Voices** | Up to 6, shared across both processor cores |
| **Sources** | Plaits (24 models), Braids (47 shapes), plus a second oscillator per voice |
| **Shapers** | Rings (3 models), multimode filter (6 types) |
| **Modulators** | Peaks, Tides, Grids, FUNC; 3 LFOs; MSEQ (4 × 16 steps); 2 envelopes |
| **Matrix** | 12 routes with amount and via; 2 direct targets per LFO; LEARN |
| **Effects** | Two slots of delay, reverb or chorus; master EQ and compressor |
| **Presets** | 50 factory + INIT (4 named knobs each), 15 user slots |
| **Playing** | Scale chords, STYLE (3 layers), RHYTHM, arpeggiator with Turing mode, 13 tunings |
| **Sequencer** | 8 banks of up to 64 steps (6 notes a step), 16-row song |
| **MIDI** | In over USB and TRS, out over USB, clock in and out |
| **USB audio** | In and out |
| **Firmware** | Image 579,012 B (of 581,564); package `fm1rack-1.67.fwsc`, identity FM-1_78016700 |

## Building

The firmware is an [fm1-base](https://github.com/charlesvestal/fm1-base) app in [`firmware/fm1/rack/`](firmware/fm1/rack/); the same C++ engine ([`engine/rack.cc`](engine/)) builds the browser version and, with `-DRACK_FM1`, the firmware. `sh firmware/tools/build_packages.sh` fetches fm1-base, pichenettes/eurorack, JieLi's toolchain and the hash-checked SDK files at fixed versions, runs the computer checks and builds the packages (Linux x86-64, or Docker on a Mac). The project page and installer are built by [`site/make_pages.py`](site/make_pages.py) into the `gh-pages` branch. More in [`firmware/README.md`](firmware/README.md).

## Contributing

- **Issues**: bugs, crashes (a photo of the screen helps), crackles, CPU readings and sound feedback are all welcome.
- **Pull requests**: welcome; please describe how you tested.
- Contributions are accepted under GPL-3.0.

## Credits and thanks

- **Émilie Gillet**: the Mutable Instruments module code (Plaits, Braids, Rings, Peaks, Tides, Grids, and in the browser version Elements, Warps, Clouds, Marbles) and stmlib. Not affiliated with or endorsed by Mutable Instruments.
- **Charles Vestal**: fm1-base, the FM-1 platform, its installer and its simulator.
- **Leo Kuroshita / Hügelton Instruments**: Felucca and felucca-bsp.
- **isod89**: SLOOP and Clipper, whose ideas shaped the sequencer (rebuilt from their descriptions; no code used) and whose README this one follows.
- **Fonts**: IBM Plex Sans Condensed on the FM-1, DotGothic16 by Fontworks in the browser version (both SIL Open Font License).

## Licence

**GPL-3.0** (see [`LICENSE`](LICENSE)). The Mutable Instruments STM32 module code and stmlib are MIT; Grids and the Felucca platform are GPL-3.0; fm1-base's app template is MPL-2.0. No warranty.

"Mutable Instruments" is a registered trademark of its owner; module names are used only to say where the code comes from. M-VAVE and FM-1 are trademarks of their respective owners.
