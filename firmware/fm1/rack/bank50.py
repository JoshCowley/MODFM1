# SPDX-License-Identifier: GPL-3.0
"""FM1 Rack (ModFM1): the factory bank of 50 (plus INIT at 0), 13 Dec 2026. It replaces the bank of 45 (bank45_rack.py, in the
repo's history). Every sound is new and is built on what one of this firmware's engines does best:
  Plaits' 6-op FM (three banks of 32 DX7 patches, HARMO picks one: bank50_lib.DX), its string and modal models, CHORDS (one key,
  a whole chord), SPEECH (words and vowels), CHIPTUNE (built-in arpeggios), PARTICLE, the virtual-analogue filter (VA VCF),
  phase distortion, the wavefolder, the wavetables and additive bumps; Braids' 47 shapes (sync, triple oscillators, the flute,
  the vowel and filter models); Rings' strings and FM voice as a resonator after any source; Tides, Peaks, Grids and FUNC.
The split follows the two-banks design Josh chose on 26 Nov (keys, plucks and bells first, then basses, pads, leads and textures):
keys 8, plucks 8, bells and mallets 7 (all KEYS), basses 8, pads 9, leads 5, textures 5 (FX). Knob grammar and the 2.49 tuning
that shaped it: bank50_lib.py. Plaits' 6-op patches are chosen by name (eurorack/plaits/resources.cc) and checked by measurement."""
import bank50_lib
from bank50_lib import P, DX, PL, BR, RG, FL, PK, TD, CHO, LF, REV, DLY

FX_EP = {"FX1": "CHORUS", "FX2": "REVERB"}


# (13 Dec 2026) after measuring every knob (bank45_report): depths raised where a knob was too faint, starts moved later where a knob
# did its work in the lower half, and K2 eased where the full tremolo made a corner too quiet or too uneven
FIXES = {
    "BARK REED": {"x": (1, .8, 1, 1)}, "PARLOUR": {"x": (1, .8, 1, 1)}, "VIRGINAL": {"x": (1, 1.9, 1, 1)},
    "CATHEDRAL": {"late": (0, 0, .3, 0)}, "BAZAAR": {"x": (1, 1.6, 1, 1)},
    "TIN PLUCK": {"x": (1, 1.7, 1, 2.4), "late": (0, .3, 0, 0)}, "HAMMER DULC": {"late": (0, 0, .3, 0)},
    "WORD PLUCK": {"x": (1, 1.7, 1, 1.8)}, "TOWER BELL": {"x": (1, 1.5, 1, 2.5)}, "TUBE CHIMES": {"x": (1, 2.4, 1, 1)},
    "ICE CELESTE": {"x": (1, 1, 1, 2.5)}, "LADDER": {"x": (1, 1, 1, 2.5)}, "SQUELCH": {"x": (1, 1, 1, 1.4), "late": (0, 0, 0, .35)},
    "WOBBLER": {"x": (1, 1, 1, 1.9)}, "PHASE BASS": {"x": (1, 1.6, 1, 1)}, "WIDESCREEN": {"late": (0, 0, .3, 0)},
    "BAMBOO": {"x": (1, 1.6, 1, 1.7), "late": (0, .3, 0, 0)}, "STARDUST": {"x": (1, 2.6, 1, 2.8), "late": (0, .3, 0, 0)},
    "NUMBERS": {"x": (1, 1.2, 1, 1), "late": (0, .3, 0, 0)}, "TUNED TOMS": {"x": (1, 1.7, 1, 1.8), "late": (0, 0, 0, .3)},
    "TELEMETRY": {"late": (0, .3, 0, .3)},
}

def bank(pool=None):
    bank50_lib.FIX.clear()
    bank50_lib.FIX.update(FIXES)
    L = []
    a = L.append
    K = "KEYS"

    # ===================================================================================================== KEYS
    a(P("SUITCASE", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 1), timbre=0.3, morph=0.5), "SHP": FL("LP", 0.55, 0.05, 0.05, 0.0, 0.6, 0.25),
         "FX1": CHO(0.15, "CHORUS", 0.3, 0.35, 0.85), "FX2": REV("PLATE", 0.45, 0.1)},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 0.9, "RELEASE": 0.35, "VEL AMT": 0.75},
        "SRC.TIMBRE .4 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH -.12 .3 1 L; SHP.DRIVE .3 .65 1 SL", "trem", move_arg="SHP.CUTOFF",
        tone_lab="BARK", tone_txt="A round, mellow tine at 0; the hammers bite harder towards the middle and the top barks and growls.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=5, level=0.55, kind="arp",
        summary="A suitcase electric piano: Plaits' 6-op FENDER 1 patch, a gentle low-pass, the amp's tremolo and pan on K2, chorus and plate."))

    a(P("BARK REED", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 4), timbre=0.32, morph=0.5), "SHP": FL("LP", 0.45, 0.1, 0.25, 0.15, 0.6, 0.35, "OWN", 0.0, 0.35, 0.3, 0.3),
         "FX1": CHO(0.12, "CHORUS", 0.25, 0.3, 0.7), "FX2": REV("PLATE", 0.35, 0.08)},
        {"ATTACK": 0.0, "DECAY": 0.7, "SUSTAIN": 0.9, "RELEASE": 0.3, "VEL AMT": 0.8},
        "SRC.TIMBRE .35 0 1 L; SHP.ENV AMT .3 0 1 L; SHP.DRIVE .35 .2 1 L; SHP.CUTOFF .2 .4 1 L; SHP.AUDIO FM .3 .7 1 SL", "trem",
        move_arg="SHP.CUTOFF", tone_lab="BARK", tone_txt="A soft, hollow reed at 0; played harder it barks, and the top is a driven, snarling reed piano.",
        rows=[["VELO", "SHP.DRIVE", 0.2], ["VELO", "SRC.TIMBRE", 0.1]], voices=5, level=0.5, kind="arp",
        summary="A reed electric piano: the 6-op Mark III patch through a driven low-pass that opens with each strike, so hard playing barks."))

    a(P("PARLOUR", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 9), timbre=0.35, morph=0.55), "SHP": FL("LP", 0.6, 0.0, 0.0, 0.0, 0.7, 0.3),
         "FX1": CHO(0.06, "CHORUS", 0.15, 0.2, 0.9), "FX2": REV("HALL", 0.55, 0.14)},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 0.9, "RELEASE": 0.45, "VEL AMT": 0.8},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SHP.CUTOFF",
        move_lab="BLOOM", move_txt="Still at 0; the strings bloom and the image widens slowly, and the top drifts like an old, detuned upright.",
        tone_lab="HAMMER", tone_txt="Soft felt hammers at 0, a brighter, harder strike by the middle; the top is a hard, metallic grand.",
        rows=[["VELO", "SRC.TIMBRE", 0.2]], voices=5, level=0.55, kind="arp", rel=0.35,
        summary="A grand piano in a small room: Plaits' 6-op GRD PIANO1 patch, velocity on the hammers, a soft hall."))

    a(P("STRUT CLAV", K, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "DELAY"},
        {"SRC": PL(DX(2, 7), timbre=0.4, morph=0.45), "SHP": FL("BP", 0.35, 0.35, 0.1, 0.35, 0.5, 0.3, "OWN", 0.0, 0.25, 0.2, 0.2),
         "FX1": CHO(0.1, "CHORUS", 0.4, 0.3, 0.7), "FX2": DLY("1/8", 0.2, 0.08, "MONO")},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.8, "RELEASE": 0.15, "VEL AMT": 0.8},
        "SHP.ENV AMT .4 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.RESO .25 .3 1 L; SHP.CUTOFF .2 .5 1 L", "wah",
        tone_lab="FUNK", tone_txt="A plain, woody clav at 0; the envelope wah opens wider with the knob and the top quacks.",
        rows=[["VELO", "SHP.CUTOFF", 0.2]], voices=5, level=0.5, kind="pluck",
        summary="A funk clavinet: the 6-op CLAVINET patch through a band-pass that each note sweeps open, a light chorus and a slap delay."))

    a(P("VIRGINAL", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 14), timbre=0.4, morph=0.5), "SHP": FL("LP", 0.65, 0.05, 0.0, 0.0, 0.6, 0.15),
         "FX1": CHO(0.08, "CHORUS", 0.2, 0.2, 0.9), "FX2": REV("HALL", 0.5, 0.15)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.9, "RELEASE": 0.4, "VEL AMT": 0.4},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SHP.CUTOFF",
        move_lab="BUFF", move_txt="Still at 0; the quills soften and the stereo widens, and the top wavers like a second, detuned register.",
        tone_lab="QUILL", tone_txt="A lute-like, muted pluck at 0, the full quill bite by the middle; the top is bright and jangling.",
        voices=5, level=0.5, kind="pluck", rel=0.4,
        summary="A harpsichord: the 6-op HARPSICH 1 patch, an open low-pass, a little chorus for the second register and a church hall."))

    a(P("JAZZ CELLAR", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(3, 1), timbre=0.4, morph=0.5), "SHP": FL("LP", 0.6, 0.0, 0.15, 0.0, 0.8, 0.0),
         "FX1": CHO(0.4, "CHORUS", 0.25, 0.45, 0.9), "FX2": REV("HALL", 0.3, 0.08)},
        {"ATTACK": 0.02, "DECAY": 0.3, "SUSTAIN": 1.0, "RELEASE": 0.12, "VEL AMT": 0.1},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.DRIVE .3 .3 1 L; SRC.MORPH .2 .5 1 L", "rotor",
        tone_lab="DRAWBAR", tone_txt="A soft, flute-like registration at 0, fuller and brighter as the drawbars come out; the top is a gritty, driven organ.",
        voices=5, level=0.4, kind="organ",
        summary="A tonewheel organ in a small club: the 6-op *Hammond 1 patch, the chorus as a rotary speaker that K2 speeds up, a little drive."))

    a(P("CATHEDRAL", K, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL(DX(3, 5), timbre=0.4, morph=0.5), "SHP": FL("LP", 0.55, 0.0, 0.0, 0.0, 0.7, 0.0),
         "FX1": CHO(0.05, "CHORUS", 0.1, 0.15, 0.9), "FX2": REV("HALL", 0.9, 0.3, 0.6)},
        {"ATTACK": 0.08, "DECAY": 0.3, "SUSTAIN": 1.0, "RELEASE": 0.6, "VEL AMT": 0.0},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SHP.CUTOFF",
        move_lab="AIR", move_txt="Still at 0; the pipes start to breathe and beat against the hall, and the top sways like air in a loft.",
        tone_lab="STOPS", tone_txt="Soft flue pipes at 0; more stops come in to a full, reedy plenum, and the top is a blaring tutti.",
        voices=5, level=0.4, kind="organ", rel=0.5,
        summary="A pipe organ in a stone church: the 6-op PIPES 1 patch, a slow speaking attack and a long hall."))

    a(P("CHORDBOX", K, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("CHORDS", 0.35, 0.3, 0.3, lpg=True, decay=0.5, colour=0.6, level=1.0), "SHP": FL("LP", 0.55, 0.1, 0.1, 0.0, 0.5, 0.3),
         "FX1": DLY("1/8D", 0.3, 0.12, "PING"), "FX2": REV("HALL", 0.5, 0.15)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.6, "RELEASE": 0.3, "VEL AMT": 0.6},
        "SRC.TIMBRE .4 0 1 L; SRC.MORPH .4 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.DECAY .3 .4 1 L", "wah",
        tone_lab="VOICING", tone_txt="Low, close voicings of soft organ tones at 0; the chord climbs into brighter inversions and saw-like tones towards the top.",
        voices=3, level=0.45, kind="pluck",
        summary="One key, a whole chord: Plaits' CHORDS model (a minor seventh chord) struck through its low-pass gate, a ping-pong delay and a hall."))

    # ===================================================================================================== PLUCKS
    a(P("GUT STRING", K, {"SRC": "PLAITS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("STRING", 0.2, 0.35, 0.55), "FX1": CHO(0.08, "CHORUS", 0.2, 0.2, 0.8), "FX2": REV("HALL", 0.45, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 1.0, "RELEASE": 0.4, "VEL AMT": 0.7},
        "SRC.TIMBRE .35 0 1 L; SRC.MORPH .2 0 1 L; SRC.HARMO .15 .4 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SRC.TIMBRE",
        move_lab="BODY", move_txt="Still at 0; the body resonance moves and the image widens; the top wavers like a loose string.",
        tone_lab="FINGER", tone_txt="Soft thumb on nylon at 0, a brighter fingernail attack by the middle; the top is metallic and inharmonic.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=4, level=0.55, kind="pluck", rel=0.4,
        summary="A nylon-string guitar from Plaits' STRING model (a plucked, damped string), velocity on the brightness of the attack, a small hall."))

    a(P("JANGLE", K, {"SRC": "BRAIDS", "SHP": "RINGS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": BR("//-_", 0.4, 0.6, AD_ATK=0.0, AD_DEC=0.15, AD_VCA=True), "SHP": RG("STRING", 0.35, 0.6, 0.6, 0.18, 0.5, 1.0, 0.55),
         "FX1": CHO(0.35, "CHORUS", 0.35, 0.3, 1.0), "FX2": REV("PLATE", 0.4, 0.1)},
        {"ATTACK": 0.0, "DECAY": 0.7, "SUSTAIN": 0.0, "RELEASE": 0.5, "VEL AMT": 0.7},
        "SHP.BRIGHT .35 0 1 L; SHP.POSITION -.12 0 1 L; SHP.EXCITE .3 0 1 L; SHP.STRUCT .25 .5 1 L", "drift", move_arg="SHP.POSITION",
        move_lab="SHIMMER", move_txt="Still at 0; the paired strings beat and the chorus widens; the top is a seasick, out-of-phase jangle.",
        tone_lab="PICK", tone_txt="A soft pick on steel strings at 0, bright and ringing by the middle; the top is hard, clanging and close to the bridge.",
        rows=[["VELO", "SHP.EXCITE", 0.2]], voices=4, level=0.55, kind="pluck", rel=0.4,
        summary="A twelve-string guitar: a short Braids pulse strums Rings' strings with a wide spread (the paired strings), a chorus and a plate."))

    a(P("LYRE", K, {"SRC": "PLAITS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("STRING", 0.05, 0.25, 0.75), "FX1": DLY("1/4", 0.25, 0.08, "PING"), "FX2": REV("HALL", 0.7, 0.2)},
        {"ATTACK": 0.0, "DECAY": 0.85, "SUSTAIN": 1.0, "RELEASE": 0.6, "VEL AMT": 0.6},
        "SRC.TIMBRE .3 0 1 L; SRC.MORPH .15 0 1 L; SRC.HARMO .15 .5 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SRC.TIMBRE",
        move_lab="RING", move_txt="Still at 0; the strings ring and drift across the stereo field, and the top wavers like a harp out of tune.",
        tone_lab="TOUCH", tone_txt="A soft, round harp string at 0, brighter and longer by the middle; the top is metallic and glassy.",
        voices=4, level=0.55, kind="pluck", rel=0.5,
        summary="A concert harp: Plaits' STRING model with a long decay and little damping, a quarter-note delay and a big hall."))

    a(P("BAZAAR", K, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL(DX(2, 12), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.6, 0.1, 0.05, 0.0, 0.6, 0.2),
         "FX1": CHO(0.1, "FLANGER", 0.15, 0.3, 0.8), "FX2": REV("HALL", 0.6, 0.18)},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 0.9, "RELEASE": 0.5, "VEL AMT": 0.6},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; SHP.RESO .3 .5 1 L", "vib", move_arg="SHP.CUTOFF",
        tone_lab="JAWARI", tone_txt="A soft, round twang at 0; the buzzing bridge comes forward by the middle and the top is a bright, nasal sitar.",
        voices=5, level=0.5, kind="pluck", rel=0.45,
        summary="A sitar: the 6-op SITAR patch with its buzzing bridge, a slow flanger for the sympathetic strings and a hall."))

    a(P("TIN PLUCK", K, {"SRC": "PLAITS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("2OP FM", 0.34, 0.25, 0.15, lpg=True, decay=0.3, colour=0.5), "FX1": DLY("1/8D", 0.35, 0.15, "PING"),
         "FX2": REV("PLATE", 0.4, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 1.0, "RELEASE": 0.3, "VEL AMT": 0.6},
        "SRC.TIMBRE .35 0 1 L; SRC.COLOUR .3 0 1 L; SRC.MORPH .25 .3 1 L; SRC.DECAY .2 .3 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="METAL", tone_txt="A soft, woody pluck at 0; the FM index rises to a bright tin can by the middle and the feedback howls at the top.",
        rows=[["VELO", "SRC.TIMBRE", 0.2]], voices=6, level=0.5, kind="pluck",
        summary="A metallic FM pluck: Plaits' 2-operator FM at a clangorous ratio struck through the low-pass gate, a ping-pong delay for arpeggios."))

    a(P("PIXEL HARP", K, {"SRC": "PLAITS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("CHIPTUNE", 0.25, 0.4, 0.3, lpg=True, decay=0.4, colour=0.8), "FX1": DLY("1/8", 0.3, 0.12, "PING"),
         "FX2": REV("HALL", 0.4, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.8, "RELEASE": 0.3, "VEL AMT": 0.4},
        "SRC.MORPH .3 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.DECAY .3 .3 1 L; SRC.HARMO .2 .6 1 SL", "trem", move_arg="SRC.MORPH",
        tone_lab="ARP", tone_txt="A soft pulse at 0; the built-in arpeggio speeds up and the pulse narrows by the middle; the top flips between chords.",
        voices=3, level=0.45, kind="pluck",
        summary="A video-game harp: Plaits' CHIPTUNE model plays a fast arpeggio of the chord on each key, through the low-pass gate and a ping-pong delay."))

    a(P("HAMMER DULC", K, {"SRC": "BRAIDS", "SHP": "RINGS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": BR("/\\-_", 0.15, 0.3, AD_ATK=0.0, AD_DEC=0.08, AD_VCA=True), "SHP": RG("STRING", 0.5, 0.55, 0.7, 0.12, 0.55, 1.0, 0.35),
         "FX1": CHO(0.15, "CHORUS", 0.2, 0.2, 0.9), "FX2": REV("HALL", 0.55, 0.15)},
        {"ATTACK": 0.0, "DECAY": 0.75, "SUSTAIN": 0.0, "RELEASE": 0.5, "VEL AMT": 0.7},
        "SHP.BRIGHT .35 0 1 L; SHP.EXCITE .3 0 1 L; SHP.DAMPING .15 .3 1 L; SHP.STRUCT .25 .5 1 L", "drift", move_arg="SHP.POSITION",
        move_lab="COURSE", move_txt="Still at 0; the doubled courses beat against each other and spread, and the top shimmers out of tune.",
        tone_lab="MALLET", tone_txt="Soft leather hammers at 0, hard wooden ones by the middle; the top rings like struck wire.",
        rows=[["VELO", "SHP.BRIGHT", 0.15]], voices=4, level=0.55, kind="pluck", rel=0.45,
        summary="A hammered dulcimer: a short Braids click strikes Rings' strings near the bridge, paired courses spread wide, a hall."))

    a(P("WORD PLUCK", K, {"SRC": "PLAITS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("SPEECH", 0.55, 0.35, 0.2, lpg=True, decay=0.45, colour=0.6), "FX1": DLY("1/8D", 0.3, 0.12, "PING"),
         "FX2": REV("HALL", 0.45, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.9, "RELEASE": 0.3, "VEL AMT": 0.5},
        "SRC.MORPH .4 0 1 L; SRC.TIMBRE .2 0 1 L; SRC.HARMO .25 .2 1 L; SRC.DECAY .25 .4 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="WORD", tone_txt="The voice says the first syllables at 0; the knob walks through the word list, and the top is a garbled, robotic chatter.",
        rows=[["RANDOM", "SRC.MORPH", 0.06]], voices=4, level=0.5, kind="pluck",
        summary="A plucked voice: Plaits' SPEECH model says a syllable on every key through its low-pass gate, a small random step through the words."))

    # ===================================================================================================== BELLS AND MALLETS
    a(P("MOTOR VIBES", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 18), timbre=0.35, morph=0.55), "SHP": FL("LP", 0.6, 0.0, 0.0, 0.0, 0.6, 0.2),
         "FX1": CHO(0.1, "CHORUS", 0.2, 0.2, 0.9), "FX2": REV("HALL", 0.5, 0.15)},
        {"ATTACK": 0.0, "DECAY": 0.8, "SUSTAIN": 0.9, "RELEASE": 0.45, "VEL AMT": 0.6},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "trem", move_arg="SHP.CUTOFF",
        move_lab="MOTOR", tone_lab="MALLET", tone_txt="Soft yarn mallets at 0, harder ones by the middle; the top rings like struck metal.",
        lfo_tgt=[("AMP.LEVEL", 0.1), ("PAN", 0.05), None, None, ("PITCH", 0.0), None],
        voices=5, level=0.5, kind="thumb", rel=0.45,
        summary="A vibraphone with its motor on: the 6-op VIBE 1 patch, a tremolo on the bars that K2 speeds up, a hall."))

    a(P("ROSEWOOD", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 16), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.6, 0.0, 0.0, 0.0, 0.6, 0.25),
         "FX1": CHO(0.05, "CHORUS", 0.2, 0.2, 0.8), "FX2": REV("PLATE", 0.4, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.9, "RELEASE": 0.3, "VEL AMT": 0.7},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SHP.CUTOFF",
        move_lab="ROLL", move_txt="Still at 0; the bars resonate and pan a little; the top wobbles like a warped bar.",
        tone_lab="MALLET", tone_txt="Rubber mallets on rosewood at 0, hard plastic by the middle; the top is a bright, clacking strike.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=5, level=0.55, kind="thumb",
        summary="A xylophone: the 6-op XYLOPHONE patch, short and woody, a plate behind it."))

    a(P("TOWER BELL", K, {"SRC": "PLAITS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("MODAL", 0.62, 0.35, 0.75), "FX1": CHO(0.06, "CHORUS", 0.1, 0.2, 0.9), "FX2": REV("HALL", 0.85, 0.25, 0.6)},
        {"ATTACK": 0.0, "DECAY": 0.9, "SUSTAIN": 1.0, "RELEASE": 0.7, "VEL AMT": 0.6},
        "SRC.TIMBRE .35 0 1 L; SRC.HARMO .15 0 1 L; SRC.MORPH .15 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SRC.TIMBRE",
        move_lab="SWING", move_txt="Still at 0; the bell swings, its partials beating and panning, and the top is a wild, swaying peal.",
        tone_lab="BRONZE", tone_txt="A dark, heavy bronze bell at 0; brighter and more clangorous by the middle; the top is a harsh, inharmonic clang.",
        voices=4, level=0.5, kind="thumb", rel=0.6,
        summary="A church tower bell: Plaits' MODAL resonator tuned inharmonic, a long decay and a big hall."))

    a(P("TUBE CHIMES", K, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(2, 22), timbre=0.35, morph=0.55), "SHP": FL("LP", 0.65, 0.0, 0.0, 0.0, 0.6, 0.15),
         "FX1": CHO(0.06, "CHORUS", 0.15, 0.2, 0.9), "FX2": REV("HALL", 0.75, 0.2)},
        {"ATTACK": 0.0, "DECAY": 0.85, "SUSTAIN": 1.0, "RELEASE": 0.6, "VEL AMT": 0.5},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .25 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift", move_arg="SHP.CUTOFF",
        move_lab="SWAY", move_txt="Still at 0; the tubes sway and beat against each other; the top is a restless shimmer.",
        tone_lab="STRIKE", tone_txt="A soft strike at 0, the hammer harder and the overtones brighter by the middle; the top clangs.",
        voices=5, level=0.5, kind="thumb", rel=0.55,
        summary="Orchestral tubular bells: the 6-op TUB BELLS patch, a long ring and a concert hall."))

    a(P("TWINKLE", K, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL(DX(2, 19), timbre=0.3, morph=0.5), "SHP": FL("LP", 0.55, 0.0, 0.0, 0.0, 0.6, 0.15),
         "FX1": DLY("1/8D", 0.3, 0.12, "PING"), "FX2": REV("HALL", 0.6, 0.18)},
        {"ATTACK": 0.0, "DECAY": 0.7, "SUSTAIN": 0.9, "RELEASE": 0.45, "VEL AMT": 0.6},
        "SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "trem", move_arg="SHP.CUTOFF",
        tone_lab="STRIKE", tone_txt="Soft, music-box bars at 0; brighter steel by the middle; the top is a sharp, glassy ping.",
        voices=5, level=0.5, kind="thumb",
        summary="A glockenspiel: the 6-op GLOKENSPL patch, a dark low-pass to keep it gentle, a ping-pong delay and a hall."))

    a(P("PANYARD", K, {"SRC": "PLAITS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("MODAL", 0.33, 0.45, 0.4), "FX1": CHO(0.08, "CHORUS", 0.2, 0.2, 0.9), "FX2": REV("PLATE", 0.45, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.7, "SUSTAIN": 1.0, "RELEASE": 0.35, "VEL AMT": 0.7},
        "SRC.TIMBRE .3 0 1 L; SRC.HARMO .12 0 1 L; SRC.MORPH .15 .3 1 L; FX 2.DAMP -.3 0 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="STICK", tone_txt="Rubber sticks on a tenor pan at 0, harder and brighter by the middle; the top is a hard, metallic ring.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=4, level=0.5, kind="thumb",
        summary="A steel pan: Plaits' MODAL resonator tuned to a pan's overtones, short and bright, a plate."))

    a(P("ICE CELESTE", K, {"SRC": "PLAITS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("ADDITIVE", 0.35, 0.45, 0.3, lpg=True, decay=0.6, colour=0.7, level=1.0), "FX1": DLY("1/4", 0.3, 0.1, "PING"),
         "FX2": REV("HALL", 0.65, 0.2)},
        {"ATTACK": 0.0, "DECAY": 0.7, "SUSTAIN": 0.9, "RELEASE": 0.45, "VEL AMT": 0.5},
        "SRC.TIMBRE .3 0 1 L; SRC.HARMO .2 0 1 L; SRC.MORPH .2 .3 1 L; SRC.DECAY .2 .3 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="SPARKLE", tone_txt="A pure, round celesta at 0; higher harmonics ring out by the middle, and the top is a cold, glassy sparkle.",
        voices=4, level=0.5, kind="thumb",
        summary="A celesta from additive harmonics: Plaits' ADDITIVE model through the low-pass gate, a delay and a hall."))

    # ===================================================================================================== BASS
    B = "BASS"
    mono = {"MODE": "LEGATO", "GLIDE": 0.08}
    a(P("SOLID STATE", B, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL(DX(1, 0), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.45, 0.1, 0.15, 0.0, 0.6, 0.2),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.15, "VEL AMT": 0.6, **mono},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .15 .3 1 L; SHP.DRIVE .3 .5 1 SL", "wah",
        tone_lab="PUNCH", tone_txt="A round, soft FM bass at 0; the attack punches harder by the middle and the top is a hard, metallic slap.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=1, level=0.5,
        summary="A punchy FM bass: the 6-op SOLID BASS patch, mono with a short glide, a low-pass to keep it round."))

    a(P("ROUNDWOUND", B, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL(DX(1, 7), timbre=0.3, morph=0.5, level=1.0), "SHP": FL("LP", 0.46, 0.05, 0.1, 0.0, 0.6, 0.3),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 0.9, "RELEASE": 0.15, "VEL AMT": 0.7, **mono},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .15 .3 1 L; SHP.DRIVE .3 .5 1 SL", "wah",
        tone_lab="PICK", tone_txt="Fingers near the neck at 0, a pick by the middle; the top is a bright, growling slap.",
        rows=[["VELO", "SHP.CUTOFF", 0.15]], voices=1, level=0.5,
        summary="An electric bass guitar: the 6-op ELEC BASS patch, velocity opening the tone, mono with a short glide."))

    a(P("LADDER", B, {"SRC": "PLAITS", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("VA VCF", 0.35, 0.3, 0.2), "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.45, "SUSTAIN": 0.8, "RELEASE": 0.15, "VEL AMT": 0.6, "M ATTACK": 0.0, "M DECAY": 0.3, **mono},
        "SRC.TIMBRE .4 0 1 L; SRC.HARMO .25 0 1 L; SRC.MORPH .3 .3 1 L; ROW @2 .15 0 1 L", "vib", move_arg="SRC.TIMBRE",
        tone_lab="FILTER", tone_txt="A dark, closed filter at 0; it opens and resonates more towards the middle, and the top is a squelching, square-wave growl.",
        rows=[["MOD ENV", "SRC.TIMBRE", 0.2]], voices=1, level=0.5,
        summary="A classic ladder-filter bass: Plaits' virtual-analogue VCF model, its filter swept by the mod envelope on each note, mono with glide."))

    a(P("SQUELCH", B, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": BR("/\\-_", 0.45, 0.5), "SHP": FL("LP24", 0.2, 0.55, 0.3, 0.45, 0.4, 0.3, "OWN", 0.0, 0.25, 0.1, 0.15),
         "FX1": DLY("1/8D", 0.3, 0.0, "PING"), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.1, "VEL AMT": 0.5, "MODE": "LEGATO", "GLIDE": 0.15},
        "SHP.ENV AMT .35 0 1 L; SHP.RESO .25 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.F DEC .2 .3 1 L; SHP.DRIVE .3 .5 1 SL", "wah",
        tone_lab="ACID", tone_txt="A soft, rubbery line at 0; the envelope and resonance rise to a squelch by the middle; the top screams.",
        rows=[["VELO", "SHP.ENV AMT", 0.2]], voices=1, level=0.45,
        summary="An acid line: a Braids saw through a resonant four-pole low-pass that each note sweeps, velocity as accent, slides between notes."))

    a(P("SYNC GROWL", B, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": BR("SYN/", 0.25, 0.5, AD_ATK=0.0, AD_DEC=0.3, AD_TIMB=0.3), "SHP": FL("LP", 0.35, 0.1, 0.2, 0.0, 0.6, 0.3),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.12, "VEL AMT": 0.6, **mono},
        "SRC.TIMBRE .3 0 1 L; SRC.AD>TIMB .25 0 1 L; SHP.CUTOFF .3 0 1 L; SHP.DRIVE .3 .5 1 SL", "wah",
        tone_lab="SYNC", tone_txt="A plain saw bass at 0; the synced oscillator sweeps higher on every note by the middle; the top tears.",
        voices=1, level=0.45,
        summary="A hard-sync bass: Braids' synced saw, its sync ratio thrown up by the internal envelope on each note, a low-pass to tame it."))

    a(P("WOBBLER", B, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": BR("//x3", 0.53, 0.47), "SHP": FL("LP", 0.25, 0.4, 0.3, 0.0, 0.5, 0.0),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 1.0, "RELEASE": 0.12, "VEL AMT": 0.3, **mono},
        "SHP.CUTOFF .3 0 1 L; SHP.RESO .2 0 1 L; SRC.TIMBRE .1 .2 1 L; SHP.DRIVE .35 .4 1 SL", None,
        k2="ROW 13 .25 0 1 L; LFO.RATE 1 .5 .3 1 T; ROW 14 .2 .4 1 SL; SHP.RESO .15 .5 1 SL",
        move_lab="WOBBLE", move_txt="A slow wobble at 0, deeper towards the middle; past 30% it steps to faster note values, and the top chatters.",
        lfo_tgt=[("SHP.CUTOFF", 0.12), ("SRC.TIMBRE", 0.0), None, None, None, None], lfo={"RATE 1": 0.3, "SYNC 1": "1/4"},
        tone_lab="FILTER", tone_txt="Dark and closed at 0, opening and resonating towards the middle; the top is a driven, biting growl.",
        voices=1, level=0.45,
        summary="A wobble bass: three detuned saws through a resonant low-pass that an LFO synced to the tempo sweeps; K2 deepens it and steps up the rate."))

    a(P("PHASE BASS", B, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("PHASE D", 0.25, 0.3, 0.3), "SHP": FL("LP", 0.45, 0.1, 0.1, 0.0, 0.6, 0.2),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.85, "RELEASE": 0.12, "VEL AMT": 0.6, "M ATTACK": 0.0, "M DECAY": 0.35, **mono},
        "SRC.TIMBRE .35 0 1 L; SRC.MORPH .25 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.HARMO .2 .5 1 L", "wah",
        tone_lab="PHASE", tone_txt="A soft, almost sine bass at 0; the phase distortion folds in brighter harmonics by the middle; the top is resonant and nasal.",
        rows=[["MOD ENV", "SRC.TIMBRE", 0.15]], voices=1, level=0.5,
        summary="A phase-distortion bass in the style of the CZ synths: Plaits' PHASE D model, its distortion swept by the mod envelope, a low-pass."))

    a(P("DEEP SQUARE", B, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": BR("SUB-", 0.5, 0.4), "SHP": FL("LP", 0.3, 0.1, 0.15, 0.2, 0.5, 0.2, "OWN", 0.0, 0.3, 0.2, 0.15),
         "FX1": CHO(0.0, "CHORUS", 0.2, 0.2, 0.6), "FX2": REV("PLATE", 0.3, 0.0)},
        {"ATTACK": 0.0, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.12, "VEL AMT": 0.5, **mono},
        "SHP.CUTOFF .3 0 1 L; SRC.COLOR .3 0 1 L; SRC.TIMBRE .25 .2 1 L; SHP.ENV AMT .2 .3 1 L", "wah",
        tone_lab="PULSE", tone_txt="A hollow square with its sub at 0; the pulse narrows and the filter opens by the middle; the top buzzes.",
        osc={"WAVE": 0, "OCTAVE": -1, "OSC LVL": 0.2, "MAIN LVL": 0.9}, voices=1, level=0.5,
        summary="A square bass with a sub-octave: Braids' SUB- shape plus the OSC's sine an octave down, a low-pass with a short envelope."))

    # ===================================================================================================== PADS
    D = "PAD"
    PADAMP = {"ATTACK": 0.45, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.55, "VEL AMT": 0.3, "SPREAD": 0.6}
    a(P("CHAMBER", D, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(3, 23), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.5, 0.05, 0.0, 0.0, 0.5, 0.1),
         "FX1": CHO(0.25, "CHORUS", 0.2, 0.35, 0.9), "FX2": REV("HALL", 0.7, 0.2)},
        dict(PADAMP, ATTACK=0.4), "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift",
        move_arg="SHP.CUTOFF", tone_lab="BOW", tone_txt="A soft, distant section at 0, bowing harder and brighter by the middle; the top is a sharp, glassy edge.",
        voices=5, level=0.45, kind="chords",
        summary="A chamber string section: the 6-op STRINGS C patch, a slow bow, a chorus for the section and a hall."))

    a(P("FANFARE", D, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(3, 29), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.5, 0.05, 0.1, 0.0, 0.6, 0.3),
         "FX1": CHO(0.1, "CHORUS", 0.2, 0.25, 0.8), "FX2": REV("HALL", 0.6, 0.15)},
        {"ATTACK": 0.05, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.3, "VEL AMT": 0.6, "SPREAD": 0.5},
        "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .15 .3 1 L; SHP.DRIVE .3 .55 1 SL", "vib", move_arg="SHP.CUTOFF",
        tone_lab="BLARE", tone_txt="A mellow, distant section at 0; the brass blares brighter by the middle and the top is a hard, buzzing tutti.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=5, level=0.45, kind="horn",
        summary="A brass section: the 6-op BRASS 1 patch, velocity for the bite, a vibrato K2 brings in, a hall."))

    a(P("MONK CHANT", D, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL("FORMANT", 0.3, 0.3, 0.4), "SHP": FL("LP", 0.5, 0.05, 0.0, 0.0, 0.5, 0.1),
         "FX1": CHO(0.3, "CHORUS", 0.15, 0.35, 0.9), "FX2": REV("HALL", 0.85, 0.25, 0.6)},
        dict(PADAMP, ATTACK=0.5), "SRC.TIMBRE .35 0 1 L; SRC.MORPH .2 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.HARMO .2 .5 1 L", "drift",
        move_arg="SRC.TIMBRE", tone_lab="VOWEL", tone_txt="A low, closed 'oo' at 0; the vowel opens through 'oh' to 'ah' by the middle; the top is a bright, nasal chant.",
        voices=4, level=0.45, kind="chords",
        summary="A male choir chanting: Plaits' FORMANT model (formant-filtered grains) on a low vowel, a chorus for the voices and a stone hall."))

    a(P("VELVET", D, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "CHORUS", "FX2": "REVERB", "MODA": "TIDES"},
        {"SRC": PL("PAIR VA", 0.3, 0.4, 0.3), "SHP": FL("LP", 0.38, 0.1, 0.05, 0.0, 0.5, 0.1), "MODA": TD("LOOP", 0.1, 0.5),
         "FX1": CHO(0.3, "CHORUS", 0.2, 0.4, 0.9), "FX2": REV("HALL", 0.7, 0.2)},
        PADAMP, "SHP.CUTOFF .35 0 1 L; SRC.MORPH .3 0 1 L; SRC.TIMBRE .2 .3 1 L; SHP.AUDIO FM .3 .7 1 SL", "drift",
        move_arg="SHP.CUTOFF", tone_lab="WARMTH", tone_txt="Dark and soft at 0, warm and open by the middle; the top has a ringing, folded edge.",
        rows=[["A TIDES", "SHP.CUTOFF", 0.08], ["A TIDE+", "SRC.HARMO", 0.06]], voices=4, level=0.45, kind="chords",
        summary="A soft analogue pad: Plaits' pair of detuned oscillators through a dark low-pass, a slow Tides loop breathing the filter and the detune."))

    a(P("FROSTBITE", D, {"SRC": "PLAITS", "SHP": "FILTER", **FX_EP},
        {"SRC": PL(DX(3, 10), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.5, 0.05, 0.0, 0.0, 0.5, 0.1),
         "FX1": CHO(0.25, "CHORUS", 0.15, 0.35, 0.9), "FX2": REV("SHIMMER", 0.8, 0.25, SHIMMER=0.25)},
        PADAMP, "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.SHIMMER .3 .5 1 SL", "drift",
        move_arg="SHP.CUTOFF", tone_lab="ICE", tone_txt="A soft, frosted pad at 0, brighter crystals by the middle; the top is cold and glassy.",
        voices=5, level=0.45, kind="chords",
        summary="An icy digital pad: the 6-op ICE PAD 2 patch, a chorus and a shimmer reverb."))

    a(P("WIDESCREEN", D, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", **FX_EP},
        {"SRC": PL(DX(3, 9), timbre=0.35, morph=0.5), "SHP": FL("LP", 0.45, 0.05, 0.0, 0.0, 0.5, 0.1), "MODA": TD("LOOP", 0.08, 0.5),
         "FX1": CHO(0.25, "CHORUS", 0.15, 0.4, 1.0), "FX2": REV("HALL", 0.9, 0.25, 0.6)},
        dict(PADAMP, ATTACK=0.55), "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; FX 2.DAMP -.3 0 1 L", "drift",
        move_arg="SHP.CUTOFF", tone_lab="SWELL", tone_txt="A distant, dark swell at 0, opening to a full, bright score by the middle; the top glares.",
        rows=[["A TIDES", "SHP.CUTOFF", 0.08]], voices=5, level=0.45, kind="chords",
        summary="A film-score pad: the 6-op SOUNDTRACK patch, a slow Tides swell on the filter, a wide chorus and a big hall."))

    a(P("SLOW MORPH", D, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", **FX_EP},
        {"SRC": PL("WAVETBL", 0.3, 0.3, 0.3), "SHP": FL("LP", 0.45, 0.05, 0.0, 0.0, 0.5, 0.1), "MODA": TD("LOOP", 0.06, 0.5),
         "FX1": CHO(0.25, "CHORUS", 0.2, 0.35, 0.9), "FX2": REV("HALL", 0.75, 0.2)},
        PADAMP, "SRC.TIMBRE .3 0 1 L; SRC.MORPH .3 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.HARMO .2 .6 1 SL", "drift",
        move_arg="SRC.MORPH", tone_lab="TABLE", tone_txt="Soft waves at 0; the scan moves into brighter, buzzier waves by the middle, and the top jumps between tables.",
        rows=[["A TIDES", "SRC.TIMBRE", 0.12], ["A TIDE+", "SRC.MORPH", 0.1]], voices=4, level=0.45, kind="chords",
        summary="An evolving wavetable pad: Plaits' WAVETBL model scanned slowly in two directions by a Tides loop, a chorus and a hall."))

    a(P("WHISPER", D, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", **FX_EP},
        {"SRC": PL("NOISE", 0.5, 0.6, 0.85), "SHP": FL("LP", 0.5, 0.05, 0.0, 0.0, 0.6, 0.1), "MODA": TD("LOOP", 0.07, 0.5),
         "FX1": CHO(0.3, "CHORUS", 0.15, 0.4, 1.0), "FX2": REV("HALL", 0.85, 0.3, 0.5)},
        dict(PADAMP, ATTACK=0.6), "SRC.MORPH .12 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.HARMO .2 .2 1 L; SRC.TIMBRE .2 .5 1 L", "drift",
        move_arg="SRC.HARMO", tone_lab="BREATH", tone_txt="A breathy, pitched hush at 0; it sharpens into a whistle by the middle, and the top is a hissing, resonant wind.",
        rows=[["A TIDES", "SRC.HARMO", 0.06]], voices=4, level=0.45, kind="chords",
        summary="A breath pad: Plaits' NOISE model (noise through two resonant, pitched filters) tuned to the keys, a slow Tides loop, chorus and hall."))

    a(P("HARMONIA", D, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", **FX_EP},
        {"SRC": PL("ADDITIVE", 0.3, 0.3, 0.4), "SHP": FL("LP", 0.5, 0.05, 0.0, 0.0, 0.5, 0.1), "MODA": TD("LOOP", 0.07, 0.5),
         "FX1": CHO(0.25, "CHORUS", 0.2, 0.35, 0.9), "FX2": REV("HALL", 0.75, 0.2)},
        PADAMP, "SRC.TIMBRE .35 0 1 L; SRC.HARMO .2 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.MORPH .2 .5 1 L", "drift",
        move_arg="SRC.TIMBRE", tone_lab="PARTIALS", tone_txt="A few low partials at 0; the peak of the harmonics climbs through the series by the middle, and the top whistles.",
        rows=[["A TIDES", "SRC.TIMBRE", 0.1]], voices=4, level=0.45, kind="chords",
        summary="An additive pad: Plaits' ADDITIVE model, its peak of harmonics walked slowly up and down the series by a Tides loop, so it sings."))

    # ===================================================================================================== LEADS
    E = "LEAD"
    LEADAMP = {"ATTACK": 0.01, "DECAY": 0.4, "SUSTAIN": 0.85, "RELEASE": 0.2, "VEL AMT": 0.4, "MODE": "LEGATO", "GLIDE": 0.12}
    a(P("SOLO SAW", E, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": BR("CSAW", 0.3, 0.4), "SHP": FL("LP24", 0.35, 0.2, 0.2, 0.25, 0.6, 0.2, "OWN", 0.02, 0.35, 0.4, 0.2),
         "FX1": DLY("1/8D", 0.3, 0.1, "PING"), "FX2": REV("HALL", 0.5, 0.12)},
        LEADAMP, "SHP.CUTOFF .35 0 1 L; SHP.ENV AMT .2 0 1 L; SRC.TIMBRE .3 .2 1 L; SHP.DRIVE .3 .55 1 SL", "vib", move_arg="SHP.CUTOFF",
        tone_lab="BITE", tone_txt="A dark, soft lead at 0; the filter opens and bites by the middle; the top is a driven, screaming saw.",
        voices=1, level=0.45,
        summary="A classic mono synth lead: Braids' CS-80-style saw through a four-pole low-pass with its own envelope, glide and a delayed vibrato."))

    a(P("BAMBOO", E, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": BR("FLUT", 0.4, 0.35), "SHP": FL("LP", 0.6, 0.0, 0.0, 0.0, 0.6, 0.2),
         "FX1": DLY("1/4", 0.25, 0.1, "PING"), "FX2": REV("HALL", 0.65, 0.2)},
        dict(LEADAMP, ATTACK=0.06, GLIDE=0.06), "SRC.TIMBRE .3 0 1 L; SRC.COLOR .25 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.AD>TIMB .2 .5 1 L", "vib",
        move_arg="SRC.TIMBRE", tone_lab="BREATH", tone_txt="A soft, breathy flute at 0; more air and a sharper edge by the middle; the top overblows.",
        voices=1, level=0.45,
        summary="A bamboo flute: Braids' FLUT physical model (an air jet and a tube), a vibrato K2 fades in, a delay and a hall."))

    a(P("SCREAMER", E, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("WAVESHP", 0.3, 0.3, 0.4), "SHP": FL("LP", 0.45, 0.15, 0.25, 0.0, 0.6, 0.2),
         "FX1": DLY("1/8D", 0.3, 0.1, "PING"), "FX2": REV("HALL", 0.45, 0.1)},
        LEADAMP, "SRC.TIMBRE .4 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.MORPH .2 .3 1 L; SHP.DRIVE .3 .5 1 SL", "vib", move_arg="SRC.TIMBRE",
        tone_lab="FOLD", tone_txt="A smooth, round lead at 0; the wavefolder adds edge by the middle and the top screams like an overdriven guitar.",
        voices=1, level=0.45,
        summary="A wavefolder lead: Plaits' WAVESHP model folding a soft tone into a screaming one as K1 rises, a low-pass, a delay."))

    a(P("AETHER", E, {"SRC": "BRAIDS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": BR("SIx3", 0.5, 0.5), "SHP": FL("LP", 0.7, 0.0, 0.0, 0.0, 0.6, 0.0),
         "FX1": DLY("1/4", 0.35, 0.12, "PING"), "FX2": REV("HALL", 0.7, 0.2)},
        dict(LEADAMP, ATTACK=0.08, GLIDE=0.3, RELEASE=0.3), "SRC.COLOR .03 0 1 L; SRC.TIMBRE .25 .3 1 L; SHP.CUTOFF .2 0 1 L; SHP.DRIVE .3 .5 1 SL",
        None, k2="ROW 17 .03 0 1 L; LFO.RATE 3 .3 .3 1 SL; ROW 13 .2 .4 1 SL; AMP.GLIDE .3 .5 1 L",
        move_lab="WAVER", move_txt="A gentle vibrato at 0, wider and faster by the middle; the top swoops between notes like a hand near an antenna.",
        lfo_tgt=[("AMP.LEVEL", 0.0), ("PAN", 0.04), None, None, ("PITCH", 0.006), None], lfo={"RATE 1": 0.3, "SHAPE 3": "SINE", "RATE 3": 0.45},
        tone_lab="VOICE", tone_txt="A pure sine at 0; a faint beating voice joins by the middle, and the top adds an octave and a driven edge.",
        voices=1, level=0.45,
        summary="A theremin: three Braids sines in unison (K1 detunes the third), a long glide and a vibrato, a delay and a hall."))

    a(P("FEEDBACKER", E, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("2OP FM", 0.25, 0.25, 0.35), "SHP": FL("LP", 0.5, 0.1, 0.15, 0.0, 0.6, 0.2),
         "FX1": DLY("1/8D", 0.3, 0.1, "PING"), "FX2": REV("HALL", 0.45, 0.1)},
        LEADAMP, "SRC.MORPH .3 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 .2 1 L; SHP.DRIVE .3 .5 1 SL", "vib", move_arg="SRC.TIMBRE",
        tone_lab="FEEDBACK", tone_txt="A clean, hollow FM tone at 0; the operator's feedback adds grit by the middle and the top tips into noise.",
        voices=1, level=0.45,
        summary="An FM lead: Plaits' 2-operator FM with the modulator fed back on itself, so K1 runs from a clean tone to a growl."))

    # ===================================================================================================== TEXTURES
    X = "FX"
    a(P("STARDUST", X, {"SRC": "PLAITS", "SHP": "RINGS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("PARTICLE", 0.4, 0.35, 0.6, level=1.0), "SHP": RG("STR+VERB", 0.3, 0.45, 0.75, 0.3, 0.75, 1.0, 0.4),
         "FX1": DLY("1/4D", 0.4, 0.15, "PING"), "FX2": REV("HALL", 0.8, 0.25)},
        dict(PADAMP, ATTACK=0.2), "SRC.TIMBRE .3 0 1 L; SHP.BRIGHT .3 0 1 L; SRC.HARMO .2 .3 1 L; SHP.STRUCT .25 .5 1 L", "drift",
        move_arg="SHP.POSITION", tone_lab="DENSITY", tone_txt="A few scattered sparks at 0, a shower of them by the middle; the top is a crackling storm.",
        voices=3, level=0.45, kind="chords",
        summary="Dust falling on strings: Plaits' PARTICLE model (random pings) excites Rings' strings and reverb, tuned to the held notes."))

    a(P("NUMBERS", X, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "PEAKS", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("SPEECH", 0.7, 0.4, 0.3), "SHP": FL("LP", 0.6, 0.05, 0.0, 0.0, 0.5, 0.1), "MODA": PK(0.3, 0.0, "LFO"),
         "FX1": DLY("1/8D", 0.35, 0.15, "PING"), "FX2": REV("HALL", 0.6, 0.18)},
        {"ATTACK": 0.02, "DECAY": 0.5, "SUSTAIN": 0.9, "RELEASE": 0.3, "VEL AMT": 0.4},
        "SRC.MORPH .4 0 1 L; SRC.TIMBRE .2 0 1 L; SRC.HARMO .15 .3 1 L; SHP.CUTOFF .2 .3 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="WORDS", tone_txt="The voice repeats a few words at 0; the knob walks it through more of its vocabulary, and the top babbles.",
        rows=[["A PEAKS", "SRC.MORPH", 0.08]], voices=4, level=0.45, kind="melodic",
        summary="A talking machine: Plaits' SPEECH model reciting its word list in tune with the keys, a Peaks LFO stepping it along, a delay."))

    a(P("TUNED TOMS", X, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("BASS DR", 0.4, 0.4, 0.45), "SHP": FL("LP", 0.6, 0.05, 0.1, 0.0, 0.5, 0.2),
         "FX1": DLY("1/8D", 0.3, 0.1, "PING"), "FX2": REV("PLATE", 0.45, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 1.0, "RELEASE": 0.3, "VEL AMT": 0.7},
        "SRC.TIMBRE .3 0 1 L; SRC.MORPH .25 0 1 L; SRC.HARMO .2 .3 1 L; SHP.CUTOFF .25 .2 1 L", "trem", move_arg="SRC.TIMBRE",
        tone_lab="SKIN", tone_txt="Soft, deep toms at 0; the attack sharpens and they ring longer by the middle; the top is a hard, booming electronic tom.",
        rows=[["VELO", "SRC.TIMBRE", 0.15]], voices=4, level=0.5, kind="pluck",
        summary="Melodic toms: Plaits' analogue BASS DR model played across the keyboard as a tuned drum, a delay and a plate."))

    a(P("GALE", X, {"SRC": "PLAITS", "SHP": "FILTER", "MODA": "TIDES", "FX1": "CHORUS", "FX2": "REVERB"},
        {"SRC": PL("NOISE", 0.3, 0.75, 0.55), "SHP": FL("BP", 0.4, 0.4, 0.0, 0.0, 0.3, 0.0), "MODA": TD("LOOP", 0.12, 0.5),
         "FX1": CHO(0.3, "CHORUS", 0.15, 0.4, 1.0), "FX2": REV("HALL", 0.85, 0.3)},
        dict(PADAMP, ATTACK=0.6, RELEASE=0.65), "SRC.MORPH .3 0 1 L; SHP.RESO .25 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.HARMO .2 .5 1 L", "drift",
        move_arg="SHP.CUTOFF", tone_lab="HOWL", tone_txt="A soft breeze at 0; the resonance rises into a howl by the middle, and the top whistles through the cracks.",
        rows=[["A TIDES", "SHP.CUTOFF", 0.2], ["A TIDE+", "SRC.MORPH", 0.1]], voices=4, level=0.45, kind="chords",
        summary="Wind: Plaits' NOISE model through a resonant band-pass that a slow Tides loop gusts up and down, a wide chorus and a hall."))

    a(P("TELEMETRY", X, {"SRC": "PLAITS", "SHP": "FILTER", "FX1": "DELAY", "FX2": "REVERB"},
        {"SRC": PL("2OP FM", 0.5, 0.3, 0.2, lpg=True, decay=0.3, colour=0.6, level=1.0), "SHP": FL("LP", 0.6, 0.1, 0.0, 0.0, 0.5, 0.1),
         "FX1": DLY("1/16", 0.4, 0.15, "PING"), "FX2": REV("PLATE", 0.45, 0.12)},
        {"ATTACK": 0.0, "DECAY": 0.6, "SUSTAIN": 1.0, "RELEASE": 0.3, "VEL AMT": 0.4},
        "SRC.TIMBRE .3 0 1 L; SRC.MORPH .25 0 1 L; SHP.CUTOFF .25 .2 1 L; SRC.DECAY .2 .4 1 L", None,
        k2="LFO.RATE 1 .4 0 1 T; ROW 13 .2 0 1 L; ROW 14 .15 .2 1 L; ROW 15 .1 .4 1 SL",
        move_lab="SCATTER", move_txt="A gentle random step in the ratio at 0; it scatters faster and wider, stepping in tempo, and the top is chattering data.",
        lfo_tgt=[("SRC.HARMO", 0.05), ("SRC.TIMBRE", 0.05), ("PAN", 0.1), None, None, None],
        lfo={"SHAPE 1": "S&H", "SYNC 1": "1/16", "SHAPE 2": "S&H", "SYNC 2": "1/8"},
        tone_lab="SIGNAL", tone_txt="Soft blips at 0; the FM index and feedback rise to bright, buzzing chirps by the middle; the top crackles.",
        voices=4, level=0.45, kind="arp",
        summary="Computer chatter: Plaits' 2-operator FM through the low-pass gate, a sample-and-hold LFO stepping the ratio in tempo, a fast delay."))

    return L
