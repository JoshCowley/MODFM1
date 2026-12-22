"""The signature presets (round 5, 22 Dec 2026): the 9 that were designed for ModFM1 in rounds 1 and 2 as a lab set, Plaits'
newer models at the centre, each built around a modulation connection, now part of the factory bank (bank45_rack.py puts them in
place of near-duplicates, see SIGNATURE there). SILK STRINGS and PHASE BASS are two of the three Josh picked as the bank's direction.
bank50_lib.py is Phase 2's preset builder, copied unchanged (the format calls_for reads is the same in both)."""
from bank50_lib import P, PL, BR, RG, FL, PK, TD, CHO, REV, DLY


def lv(name, d):
    return d


def signature():
    L = []
    a = L.append
    # 1. TERRAFORM: Plaits' wave terrain; Tides' two outputs draw the path over the terrain (TIMBRE and MORPH), each note its own start
    a(P("TERRAFORM", "PAD", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("TERRAIN", 0.35, 0.4, 0.45, False, 0.5, 0.5, 0.8), "SHP": FL("LP", 0.58, 0.1, 0.05, 0.1, 0.65, 0.15, fa=0.6, fd=0.8, fs=0.7, fr=0.6),
         "MODA": TD("LOOP", 0.06, 0.55, 0.25, 0.45),
         "FX1": CHO(0.38, "CHORUS", 0.22, 0.45, 0.95), "FX2": REV("SHIMMER", 0.85, 0.3, 0.45, PRE=0.3, SHIMMER=0.18, **{"LO CUT": 0.45})},
        {"ATTACK": 0.45, "DECAY": 0.6, "SUSTAIN": 0.92, "RELEASE": 0.62, "VEL AMT": 0.35, "SPREAD": 0.8},
        "SRC.TIMBRE .25 0 1 L; SRC.MORPH .2 0 1 L; SHP.CUTOFF .25 .1 1 L; FX 2.SHIMMER .3 .5 1 SL", "drift", move_arg="SRC.TIMBRE",
        tone_lab="TERRAIN", tone_txt="Smooth hills at 0; the path climbs into ridged, brighter ground through the middle; the top is jagged.",
        rows=[["A TIDES", "SRC.TIMBRE", 0.25], ["A TIDE+", "SRC.MORPH", 0.18], ["RANDOM", "SRC.MORPH", 0.08]],
        voices=4, level=lv("TERRAFORM", 0.443), kind="chords", macros=(0.3, 0.25, 0.3, 0.05),
        summary="Plaits' wave terrain, with Tides drawing a slow path across it in two directions: a pad that keeps changing shape."))

    # 2. MODAL BLOOM: Plaits' modal resonator, struck harder and brighter by velocity; its own decay ringing into a ducked delay
    a(P("MODAL BLOOM", "KEYS", {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("MODAL", 0.45, 0.55, 0.45, False, 0.55, 0.5, 0.85), "SHP": FL("LP", 0.7, 0.05, 0.05, 0.0, 0.6, 0.2),
         "FX1": DLY("1/8D", 0.3, 0.18, "PING", DUCK=0.45, WIDTH=1.0), "FX2": REV("PLATE", 0.6, 0.24, 0.4, PRE=0.22, **{"LO CUT": 0.42})},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 0.4, "RELEASE": 0.5, "VEL AMT": 0.65, "SPREAD": 0.65},
        "SRC.TIMBRE .3 0 1 L; SRC.HARMO .2 0 1 L; SRC.MORPH .2 .2 1 L; SRC.DECAY .25 .4 1 SL", "trem", move_arg="SRC.MORPH",
        tone_lab="STRIKE", tone_txt="A soft wooden knock at 0; the mallet hardens and the body turns to glass through the middle; the top rings out.",
        rows=[["VELO", "SRC.TIMBRE", 0.22], ["RANDOM", "SRC.MORPH", 0.06], ["KEY TRK", "SRC.DECAY", -0.1]],
        voices=4, level=lv("MODAL BLOOM", 0.749), kind="pluck", rel=0.45, macros=(0.3, 0.15, 0.3, 0.05),
        summary="Plaits' modal resonator: velocity strikes harder and brighter, high notes ring shorter, a ducked dotted delay and a plate."))

    # 3. TALK GRID: Plaits' formant model, Grids' pattern moving the mouth in tempo
    a(P("TALK GRID", "FX", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "GRIDS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("FORMANT", 0.45, 0.45, 0.4, False, 0.5, 0.5, 0.85), "SHP": FL("LP", 0.6, 0.15, 0.1, 0.0, 0.6, 0.1),
         "MODA": {"X": 0.4, "Y": 0.55, "FILL": 0.6, "OUT": "SD", "CHAOS": 0.1, "DECAY": 0.2},
         "FX1": DLY("1/8", 0.3, 0.18, "PING", DUCK=0.35, WIDTH=1.0), "FX2": REV("HALL", 0.7, 0.2, 0.5, PRE=0.2, **{"LO CUT": 0.45})},
        {"ATTACK": 0.01, "DECAY": 0.6, "SUSTAIN": 0.85, "RELEASE": 0.35, "VEL AMT": 0.4, "SPREAD": 0.6},
        "SRC.MORPH .3 0 1 L; SRC.TIMBRE .25 0 1 L; SHP.CUTOFF .2 .2 1 L; SHP.DRIVE .3 .6 1 SL", "wah", move_arg="SHP.CUTOFF",
        tone_lab="WORDS", tone_txt="A murmur at 0; the syllables open and change faster through the middle; the top is a chattering robot.",
        rows=[["A GRID", "SRC.MORPH", 0.35], ["A ACCENT", "SRC.TIMBRE", 0.2]], voices=4, level=lv("TALK GRID", 0.53), kind="chords",
        macros=(0.3, 0.1, 0.3, 0.05),
        summary="Plaits' formant voice, with Grids' drum map moving the vowels in tempo: held notes talk in rhythm."))

    # 4. PHASE QUAKE: phase distortion bass with a square an octave down, the filter's own envelope, mono glide
    a(P("PHASE QUAKE", "BASS", {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("PHASE D", 0.5, 0.45, 0.35, False, 0.5, 0.5, 0.85), "SHP": FL("LP24", 0.32, 0.25, 0.3, 0.4, 0.45, 0.25, "OWN", 0.0, 0.28, 0.25, 0.2),
         "FX1": CHO(0.1, "CHORUS", 0.2, 0.3, 0.6), "FX2": REV("PLATE", 0.3, 0.05, 0.6, **{"LO CUT": 0.7})},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.85, "RELEASE": 0.18, "VEL AMT": 0.5, "MODE": "LEGATO", "GLIDE": 0.06, "SPREAD": 0.0},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.ENV AMT .2 .2 1 L; SHP.DRIVE .35 .5 1 SL", "wah", move_arg="SHP.CUTOFF",
        tone_lab="QUAKE", tone_txt="A round, soft bass at 0; the phase distortion and filter bite grow through the middle; the top roars.",
        rows=[["VELO", "SHP.ENV AMT", 0.18], ["VELO", "SRC.TIMBRE", 0.1]], voices=1, level=lv("PHASE QUAKE", 0.532), kind="bass",
        macros=(0.3, 0.0, 0.1, 0.1), osc={"WAVE": 3, "OCTAVE": -1, "OSC LVL": 0.35, "MAIN LVL": 0.9}, rel=0.2,
        summary="A mono bass from Plaits' phase distortion: a square an octave below, a 24 dB filter with a snappy envelope, velocity to bite."))

    # 5. INVERSIA: Plaits' chord model; Tides slowly turns the chord's voicing (TIMBRE) while the filter breathes
    a(P("INVERSIA", "PAD", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("CHORDS", 0.3, 0.45, 0.35, False, 0.5, 0.5, 0.8), "SHP": FL("LP", 0.5, 0.12, 0.05, 0.15, 0.6, 0.15, fa=0.5, fd=0.8, fs=0.7, fr=0.6),
         "MODA": TD("LOOP", 0.05, 0.5, 0.0, 0.5),
         "FX1": CHO(0.4, "CHORUS", 0.2, 0.45, 0.95), "FX2": REV("HALL", 0.85, 0.3, 0.45, PRE=0.3, **{"LO CUT": 0.45})},
        {"ATTACK": 0.4, "DECAY": 0.6, "SUSTAIN": 0.9, "RELEASE": 0.6, "VEL AMT": 0.3, "SPREAD": 0.8},
        "SRC.MORPH .25 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.TIMBRE .15 .3 1 L; SHP.RESO .15 .5 1 SL", "drift", move_arg="SHP.CUTOFF",
        tone_lab="WAVE", tone_txt="A soft, organ-like chord at 0; the waves brighten towards strings and saws through the middle; the top is a wide buzz.",
        rows=[["A TIDES", "SRC.TIMBRE", 0.22], ["A TIDE+", "SHP.CUTOFF", 0.12]], voices=2, level=lv("INVERSIA", 0.617), kind="chords",
        macros=(0.3, 0.25, 0.3, 0.05),
        summary="One key, a whole chord: Plaits' chord model with Tides turning the voicing slowly over a breathing filter."))

    # 6. SILK STRINGS: Plaits' string machine with a Peaks LFO swinging the ensemble, a slow swell and a hall
    a(P("SILK STRINGS", "PAD", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "PEAKS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("STR MACH", 0.35, 0.5, 0.5, False, 0.5, 0.5, 0.8), "SHP": FL("LP", 0.55, 0.08, 0.05, 0.1, 0.6, 0.2, fa=0.6, fd=0.8, fs=0.7, fr=0.6),
         "MODA": PK(0.18, 0.35, "LFO"),
         "FX1": CHO(0.45, "ENSEMBLE" if False else "CHORUS", 0.25, 0.5, 1.0), "FX2": REV("HALL", 0.85, 0.28, 0.45, PRE=0.28, **{"LO CUT": 0.45})},
        {"ATTACK": 0.5, "DECAY": 0.6, "SUSTAIN": 0.95, "RELEASE": 0.65, "VEL AMT": 0.3, "SPREAD": 0.85},
        "SRC.TIMBRE .25 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .2 .3 1 L; SHP.RESO .15 .5 1 SL", "drift", move_arg="SRC.MORPH",
        tone_lab="BOW", tone_txt="Soft, distant strings at 0; the bows dig in and the section brightens through the middle; the top is a searing wall.",
        rows=[["A PEAKS", "SRC.MORPH", 0.2], ["RANDOM", "SRC.TIMBRE", 0.06]], voices=4, level=lv("SILK STRINGS", 0.677), kind="chords",
        macros=(0.3, 0.25, 0.3, 0.05),
        summary="Plaits' string machine with a Peaks LFO swinging the ensemble, a slow bow and a long hall."))
    # 7. SWARM HEAVEN: Plaits' swarm of eight sawtooth grains; Tides spreads the swarm and Peaks drifts its density
    a(P("SWARM HEAVEN", "PAD", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", "MODB": "PEAKS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("SWARM", 0.45, 0.35, 0.4, False, 0.5, 0.5, 0.8), "SHP": FL("LP", 0.5, 0.1, 0.05, 0.1, 0.6, 0.15, fa=0.6, fd=0.8, fs=0.7, fr=0.6),
         "MODA": TD("LOOP", 0.05, 0.5, 0.0, 0.5), "MODB": PK(0.1, 0.3, "LFO"),
         "FX1": CHO(0.3, "CHORUS", 0.2, 0.4, 0.9), "FX2": REV("SHIMMER", 0.88, 0.32, 0.45, PRE=0.3, SHIMMER=0.15, **{"LO CUT": 0.45})},
        {"ATTACK": 0.5, "DECAY": 0.6, "SUSTAIN": 0.92, "RELEASE": 0.65, "VEL AMT": 0.3, "SPREAD": 0.8},
        "SRC.TIMBRE .25 0 1 L; SHP.CUTOFF .25 .1 1 L; SRC.MORPH .2 .3 1 L; FX 2.SHIMMER .3 .5 1 SL", "drift", move_arg="SRC.TIMBRE",
        tone_lab="SWARM", tone_txt="A soft, choir-like cloud at 0; the swarm spreads and brightens through the middle; the top is a wall of saws.",
        rows=[["A TIDES", "SRC.TIMBRE", 0.2], ["B PEAKS", "SRC.MORPH", 0.15], ["RANDOM", "SRC.HARMO", 0.04]],
        voices=3, level=lv("SWARM HEAVEN", 0.54), kind="chords", macros=(0.3, 0.25, 0.3, 0.05),
        summary="Plaits' swarm of sawtooth grains, spread by Tides and thickened by Peaks: a supersaw pad that keeps moving."))

    # 8. CHIP SPARK: Plaits' chiptune model for arps; velocity picks a brighter pulse, each note its own arpeggio speed
    a(P("CHIP SPARK", "KEYS", {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("CHIPTUNE", 0.5, 0.4, 0.35, False, 0.5, 0.5, 0.75), "SHP": FL("LP", 0.55, 0.1, 0.05, 0.25, 0.6, 0.3, "OWN", 0.0, 0.3, 0.2, 0.3),
         "FX1": DLY("1/16", 0.35, 0.18, "PING", DUCK=0.5, WIDTH=1.0), "FX2": REV("PLATE", 0.5, 0.15, 0.45, PRE=0.2, **{"LO CUT": 0.45})},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.2, "RELEASE": 0.35, "VEL AMT": 0.55, "SPREAD": 0.6},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .25 .2 1 L; FX 1.FEEDBACK .3 .5 1 SL", "trem", move_arg="SRC.MORPH",
        tone_lab="PULSE", tone_txt="A round, hollow square at 0; thinner pulses and a sharper bite through the middle; the top is pure 8-bit.",
        rows=[["VELO", "SRC.TIMBRE", 0.2], ["RANDOM", "SRC.MORPH", 0.1]],
        voices=6, level=lv("CHIP SPARK", 0.69), kind="arp", macros=(0.3, 0.2, 0.3, 0.05),
        summary="Plaits' chiptune voice as an arp pluck: velocity sharpens the pulse, a sixteenth-note ping-pong delay."))

    # 9. PHASE BASS: Plaits' phase distortion, its bend opened by the filter envelope's own shape (Peaks AD per note)
    a(P("PHASE BASS", "BASS", {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "PEAKS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("PHASE D", 0.5, 0.3, 0.4, False, 0.5, 0.5, 0.85), "SHP": FL("LP24", 0.38, 0.2, 0.4, 0.3, 0.45, 0.25, "OWN", 0.0, 0.3, 0.35, 0.2),
         "MODA": PK(0.05, 0.35, "ENV"),
         "FX1": CHO(0.1, "CHORUS", 0.2, 0.3, 0.5), "FX2": REV("PLATE", 0.3, 0.05, 0.6, **{"LO CUT": 0.75})},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.85, "RELEASE": 0.18, "VEL AMT": 0.5, "MODE": "LEGATO", "GLIDE": 0.05, "SPREAD": 0.0},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.DRIVE .25 .3 1 L; SHP.RESO .2 .5 1 SL", "wah", move_arg="SHP.CUTOFF",
        tone_lab="BEND", tone_txt="A round, wooden sub at 0; the phase bends into a nasal, resonant bark through the middle; the top squelches.",
        rows=[["A PEAKS", "SRC.TIMBRE", 0.25], ["VELO", "SHP.ENV AMT", 0.15]],
        voices=1, level=lv("PHASE BASS", 0.45), kind="bass", macros=(0.3, 0.15, 0.15, 0.1),
        summary="Plaits' phase distortion as a bass: each note's Peaks envelope bends the wave open and shut, mono and gliding."))
    return L
