"""FM1 Rack update 66: the factory bank of 45 (plus INIT at 0), from the two-banks design (project doc fm1-two-banks-design.md,
26 Nov 2026), built for the knob layer (update 66, from FM1 Phase 2's update 18).

The split (Josh, 26 Nov: "the latest"): keys 8, plucks 8, bells and mallets 7, basses 7, pads 5, leads 4, textures 6. The firmware's
categories are kept (KEYS holds the keys, plucks and bells; FX the textures). Each preset starts from the FM1 Rack preset nearest to it
(already levelled and in tune), changed as the design says, then gets four knobs of 4 to 8 targets each (presets_bank45.spec: the
grammar "DEST depth start end curve", curves L SL F T S).

Where the design could not be followed on FM1 Rack (Lite build):
  GAMELAN, MARBLE BELLS: Marbles is not in the Lite firmware. GAMELAN plays as an inharmonic MODAL bell with no pattern; MARBLE BELLS
  becomes RANDOM BELLS (an S&H LFO stepping the bell's harmonics and brightness, not its pitch).
  MALLET GRID: the AUTO gate (Grids playing a held note) is not in the presets' format. It becomes GRID GATE: Grids' accent gating a held
  chord's level and brightness.
  CLAV, KOTO, SYMPATHY, SYNTH PLUCK, VIBES, VOX CHOIR, SITAR DRONE keep the engine of the FM1 Rack preset they start from where the
  design named another (CH CLAV's Plaits WAVESHP, CH KOTO's and CH HARP's Braids PLUK into Rings, ...).
Plaits' 6-op patches (HARMO picks one of 32 in each bank) are chosen by measurement, not by ear: check them."""
import copy
from presets_bank45 import spec
from presets_batch3 import FL, PK, TD
from presets_batch2 import CHO, LF
from presets_granular import REV, DLY

SNAME = {"SRC": "SRC", "SHP": "SHP", "MODA": "MOD A", "MODB": "MOD B", "FX1": "FX 1", "FX2": "FX 2"}


# a knob's fourth target where the older preset's converted row went with a module the design replaced (each knob has 4 to 8)
EXTRA = {
    "SOFT TINE": {3: "FX 2.PRE .3 .4 1 L", 4: "FX 1.TONE -.3 .5 1 L"},
    "FELT KEYS": {3: "AMP.RELEASE .2 .5 1 S"},
    "TOY PIANO": {3: "FX 2.SIZE .2 .4 1 L", 4: "SRC.TIMBRE .2 .7 1 SL"},
    "FM GLASS": {4: "AMP.SPREAD .2 .4 1 L"},
    "KS PLUCK": {3: "FX 2.SIZE .2 .4 1 L"},
    "NYLON": {3: "AMP.RELEASE .2 .5 1 S"},
    "KOTO": {3: "FX 2.SIZE .2 .4 1 L"},
    "SYMPATHY": {3: "AMP.RELEASE .2 .5 1 S"},
    "WEST PLUCK": {2: "MOD A.K1 .2 .5 1 L", 3: "FX 2.SIZE .2 .4 1 L"},
    "PIZZICATO": {3: "AMP.RELEASE .2 .5 1 S"},
    "CHIP ARP": {1: "SRC.HARMO .1 .6 1 L", 3: "FX 1.TONE .3 .3 1 L"},
    "KALIMBA": {4: "SRC.TIMBRE .2 .7 1 SL"},
    "MBIRA": {3: "AMP.RELEASE .2 .5 1 S"},
    "DX BELL": {3: "AMP.RELEASE .2 .5 1 S", 4: "AMP.SPREAD .2 .4 1 L"},
    "GAMELAN": {4: "SRC.HARMO .1 .7 1 SL"},
    "MUSIC BOX": {4: "SHP.DRIVE .3 .7 1 SL"},
    "YOI BASS": {3: "AMP.VEL AMT .2 .4 1 L", 4: "SRC.TIMBRE .2 .7 1 SL"},
    "TALK LEAD": {3: "FX 2.SIZE .2 .4 1 L"},
    "FM LEAD": {3: "FX 2.SIZE .2 .4 1 L", 4: "SRC.HARMO .1 .7 1 SL"},
    "CHIP LEAD": {3: "FX 1.TONE .3 .3 1 L"},
    "TERRAIN": {4: "AMP.SPREAD .3 .3 1 L"},
    "RANDOM BELLS": {3: "FX 2.SIZE .2 .4 1 L", 4: "AMP.DECAY .2 .4 1 L"},
    "GHOST VOICE": {3: "FX 2.SIZE .2 .4 1 L"},
}


def R(pool, src, name, cat, k, slots=None, edit=None, rows=(), move="subtle", summary="", kind="", voices=None, mode=None, level=None,
      lfo=None, note=""):
    """a preset from the FM1 Rack preset `src`: slots {slot: (module, params)} replace a slot's module (its rows go), edit {section: {label: v}}
    changes values; rows are matrix rows added (ROW @1 ... in the knobs' targets)"""
    q = copy.deepcopy(next(p for p in pool if p["name"] == src))
    for sl, (mod, par) in (slots or {}).items():
        q["slots"][sl] = mod
        q["p"][sl] = dict(par) if mod else {}
        nm = SNAME[sl]
        q["matrix"] = [r for r in q["matrix"] if not r[1].startswith(nm + ".") and not (sl in ("MODA", "MODB") and r[0].startswith(nm[-1] + " "))]
    for sect, kv in (edit or {}).items():
        if sect == "AMP":
            q["amp"].update(kv)
        elif sect == "LFO":
            q.setdefault("lfo", {}).update(kv)
        else:
            q["p"].setdefault(sect, {}).update(kv)
    if lfo:
        q.setdefault("lfo", {}).update(lfo)
    if mode:
        q["amp"]["MODE"] = mode
    if voices:
        q["fm1_voices"] = voices
    elif mode in ("MONO", "LEGATO"):
        q["fm1_voices"] = 1
    elif not q.get("fm1_voices"):
        q["fm1_voices"] = 6
    if mode == "POLY" and "MODE" in q["amp"]:
        del q["amp"]["MODE"]
    for kk, more in EXTRA.get(name, {}).items():     # (a fourth target where the older preset's rows went with a replaced module)
        lab, sen, txt = k[kk - 1]
        k = list(k)
        k[kk - 1] = (lab, sen, txt + "; " + more)
    tmp = "__" + name
    q["name"] = tmp
    out = spec(tmp, name=name, cat=cat, level=level, move=move, k=k, rows=rows, summary=summary, kind=kind, note=note, pool=[q])
    out["bank45"]["src"] = src                  # (the FM1 Rack preset it came from: saves on the older bank map to it)
    return out


def bank(pool):
    P = lambda *a, **kw: R(pool, *a, **kw)
    L = []
    a = L.append
    RND = ["RANDOM", "PITCH", 0.0]

    # ------------------------------------------------------------------------------------------------ KEYS (8)
    a(P("CH ROUND EP", "DX TINE", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.62, reso=0.1, drive=0.05, key=0.6, vel=0.3))},
        edit={"SRC": {"MODEL": "6OP FM 1", "HARMO": 0.03, "TIMBRE": 0.03}}, rows=[["LFO 1", "AMP.LEVEL", 0.0], ["LFO 1", "PAN", 0.0], RND], lfo={"SHAPE 1": "SINE", "RATE 1": 0.35},
        summary="The bank's reference FM electric piano: Plaits' 6-op FM, a low-pass that opens with velocity, chorus and a plate.",
        k=[("TINE", "Mellow at 0, a bright bark on hard notes by the middle, a metallic clang at the top.",
            "SRC.ENV>TIMB .3 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.VEL AMT .3 .3 1 L; SHP.AUDIO FM .4 .75 1 SL"),
           ("TREMOLO", "No tremolo at 0, a slow stereo tremolo by the middle, a fast throb at the top.",
            "ROW @1 .5 .1 1 S; ROW @2 .6 .2 1 L; LFO.RATE 1 .45 .5 1 SL"),
           ("ROOM", "Dry, then chorus and plate; at the top the chorus feeds back and the notes ring on.",
            "FX 2.SIZE .3 .2 1 L; AMP.RELEASE .3 .4 1 S; FX 1.FEEDBACK .5 .7 1 SL"),
           ("DIRT", "Drive, then saturation and a per-note pitch scatter near the top.",
            "SHP.DRIVE .5 0 1 L; SHP.RESO .3 .3 1 L; ROW @3 .06 .7 1 SL; SRC.MORPH .3 .6 1 SL")]))
    a(P("CH ROUND EP", "SOFT TINE", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.55, reso=0.05, key=0.6, vel=0.2)),
                                                               "FX1": ("DELAY", DLY("1/4", fb=0.25, mix=0.1, mode="TAPE", WOW=0.2)),
                                                               "FX2": ("REVERB", REV("HALL", size=0.7, mix=0.25))},
        edit={"SRC": {"TIMBRE": 0.04}}, rows=[["LFO 3", "PITCH", 0.0], RND], lfo={"SHAPE 3": "SINE", "RATE 3": 0.3},
        summary="A softer FM tine for ballads: a round 2-op note through a tape echo and a hall.",
        k=[("BELL", "A round, near-sine note at 0, a glassy partial by the top.", "SRC.HARMO .08 .2 1 L; SRC.ENV>TIMB .3 0 1 L; SRC.MORPH .3 .7 1 SL"),
           ("WOBBLE", "A gentle vibrato, then tape wow.", "ROW @1 .03 0 1 S; FX 1.WOW .5 .4 1 SL; LFO.RATE 3 .3 .5 1 SL"),
           ("HALL", "The hall grows and the notes ring longer; at the top the damping lifts.", "FX 2.SIZE .25 0 1 L; AMP.RELEASE .3 .3 1 S; FX 2.DAMP -.4 .7 1 SL"),
           ("TAPE", "More echo, then feedback and a worn, scattered pitch.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .45 .5 1 SL; ROW @2 .05 .75 1 SL")]))
    a(P("CH REED KEYS", "REED EP", "KEYS", kind="chords", move="medium", slots={"SHP": ("FILTER", FL("LP", cut=0.6, reso=0.15, drive=0.2, key=0.5, vel=0.7, SAT="ASYM"))},
        rows=[["LFO 1", "AMP.LEVEL", 0.0], ["LFO 1", "PAN", 0.0]], lfo={"SHAPE 1": "SINE", "RATE 1": 0.4},
        summary="A reedy, barking electric piano: velocity drives a saturating low-pass, chorus and a plate around it.",
        k=[("BARK", "Only hard notes growl at 0; every note barks at the top.", "SHP.VEL AMT .3 0 1 L; SHP.DRIVE .3 .2 1 L; SRC.TIMBRE .3 0 1 L; SHP.AUDIO FM .35 .75 1 SL"),
           ("VIBE", "Tremolo, then a pan sweep; fast at the top.", "ROW @1 .5 .1 1 S; ROW @2 .5 .3 1 L; LFO.RATE 1 .45 .6 1 SL"),
           ("ROOM", "Chorus and plate grow; at the top the chorus feeds back.", "FX 2.SIZE .3 .2 1 L; AMP.RELEASE .25 .4 1 S; FX 1.FEEDBACK .5 .7 1 SL"),
           ("AMP", "Drive into hard saturation, then a grainy edge.", "SHP.GAIN .5 0 1 L; SHP.RESO .3 .3 1 L; SRC.MORPH .4 .6 1 SL; SHP.DRIVE .4 .7 1 SL")]))
    a(P("CH CLAV", "CLAV", "KEYS", kind="arp", move="medium", slots={"MODA": ("PEAKS", PK(k1=0.1, k2=0.3, func="ENV")), "FX2": ("REVERB", REV("PLATE", size=0.4, mix=0.12))},
        rows=[["A PEAKS", "SHP.CUTOFF", 0.0], ["LFO 2", "SHP.CUTOFF", 0.0]], lfo={"SHAPE 2": "SINE", "RATE 2": 0.45},
        summary="A funk clavinet: a nasal pluck through a low-pass, Peaks' envelope for a wah, a flanger and a small plate.",
        k=[("PICKUP", "Thin and nasal at 0, fuller in the middle, a hard snap at the top.", "SHP.ENV AMT .3 0 1 L; SRC.HARMO .2 .3 1 L; SHP.VEL AMT .3 .5 1 L"),
           ("WAH", "Peaks' envelope opens the filter on each note, then an auto-wah joins.", "ROW @1 .5 0 1 L; MOD A.K2 .4 .2 1 L; ROW @2 .4 .6 1 SL; LFO.RATE 2 .3 .7 1 SL"),
           ("PHASE", "The flanger comes in; at the top it runs away.", "FX 1.MIX .3 .1 1 L; FX 1.FEEDBACK .5 .6 1 SL; FX 1.RATE .3 .5 1 L"),
           ("FUZZ", "Drive, then a folded edge.", "SHP.DRIVE .5 0 1 L; SHP.GAIN .4 .3 1 L; SRC.MORPH .4 .7 1 SL")]))
    a(P("CH NYLON", "FELT KEYS", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.4, reso=0.05, key=0.85, vel=0.3)),
                                                              "FX1": ("REVERB", REV("HALL", size=0.7, mix=0.25))},
        edit={"SRC": {"TIMBRE": 0.15}}, rows=[["LFO 3", "PITCH", 0.0], RND], lfo={"SHAPE 3": "DRIFT", "RATE 3": 0.15},
        summary="A muffled felt piano from Plaits' string model, a low-pass that follows the keys, a hall.",
        k=[("HAMMER", "A muffled felt at 0, an open, bright hammer at the top.", "SRC.TIMBRE .4 0 1 L; SHP.CUTOFF .35 0 1 L; SRC.ENV>TIMB .3 .3 1 L"),
           ("SUSTAIN", "Short, damped notes to long rings.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .4 .2 1 S; AMP.SUSTAIN .3 .5 1 L"),
           ("ROOM", "The hall opens; long tails at the top.", "FX 1.MIX .4 0 1 L; FX 1.SIZE .2 .3 1 L; FX 1.PRE .3 .5 1 L"),
           ("DETUNE", "A honky-tonk spread, then a wobbling, worn upright.", "AMP.SPREAD .4 0 1 L; ROW @1 .03 .4 1 SL; ROW @2 .05 .8 1 SL")]))
    a(P("CH DRAWBAR", "DRAWBARS", "KEYS", kind="chords", slots={"FX1": ("CHORUS", CHO(0.4, "VIBRATO", 0.2, 0.4, 0.0)), "FX2": ("REVERB", REV("PLATE", size=0.45, mix=0.15))},   # (round 2: WIDTH 0.7 -> 0, as VIBES)
        edit={"SRC": {"AUX MIX": 1.0}}, rows=[["LFO 1", "PAN", 0.0]], lfo={"SHAPE 1": "SINE", "RATE 1": 0.2},
        summary="A drawbar organ from Plaits' additive model, a vibrato-chorus rotor and a plate.",
        k=[("DRAWBAR", "From a flute stop through full drawbars to a bright, buzzing top.", "SRC.HARMO .3 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.MORPH .3 .5 1 L"),
           ("ROTOR", "The rotor from slow to fast; the pan follows.", "FX 1.RATE .6 0 1 L; FX 1.DEPTH .3 .3 1 L; LFO.RATE 1 .6 0 1 L; ROW @1 .5 .2 1 L"),
           ("ROOM", "The plate grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .3 .3 1 L; AMP.RELEASE .2 .5 1 L; FX 1.MIX .2 0 1 L"),
           ("OVERDRV", "A warm overdrive, then a buzz at the top.", "AMP.VEL AMT -.3 .4 1 L; SRC.MORPH .3 .6 1 SL; SRC.TIMBRE .2 .7 1 SL; FX 1.FEEDBACK .3 .8 1 SL")]))
    a(P("CH MUSIC BOX", "TOY PIANO", "KEYS", kind="arp", slots={"SHP": ("FILTER", FL("LP", cut=0.75, reso=0.05, key=0.6)),
                                                              "FX1": ("DELAY", DLY("1/8D", fb=0.3, mix=0.15)), "FX2": ("REVERB", REV("PLATE", size=0.5, mix=0.15))},
        edit={"SRC": {"OCTAVE": 1}}, rows=[RND], summary="A toy piano: Plaits' modal struck high and bright, a ping-pong echo and a plate.",
        k=[("METAL", "Wood at 0, glass by the middle, a tinny clank at the top.", "SRC.HARMO .4 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("RING", "Short to long rings.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .4 .2 1 S; AMP.DECAY .3 .3 1 L"),
           ("ECHO", "The echo grows; at the top it runs on.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .45 .5 1 SL; FX 2.MIX .2 .2 1 L"),
           ("BROKEN", "Out of tune and grainy at the top.", "ROW @1 .08 .3 1 SL; SHP.DRIVE .5 .4 1 L; SHP.RESO .4 .6 1 SL")]))
    a(P("CH GLASS BELL", "FM GLASS", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.45, reso=0.1, key=0.6, vel=0.3)), "FX1": ("CHORUS", CHO(0.35, "CHORUS", 0.25, 0.4, 0.8)),
                                                                 "FX2": ("REVERB", REV("SHIMMER", size=0.75, mix=0.25, SHIMMER=0.15))},
        edit={"SRC": {"MODEL": "6OP FM 2", "HARMO": 0.03}},
        summary="An 80s crystal FM piano: Plaits' 6-op through a low-pass that opens with K1 and velocity, chorus and a low shimmer.",
        k=[("CRYSTAL", "Soft at 0, glassy in the middle, hard and bright at the top.", "SHP.CUTOFF .4 0 1 L; SHP.VEL AMT .3 .2 1 L; SHP.RESO .2 .5 1 L; SHP.DRIVE .3 .6 1 SL"),
           ("SHIMMER", "The shimmer rises out of the tail.", "FX 2.SHIMMER .6 0 1 L; FX 2.MIX .3 .2 1 L; FX 2.SIZE .2 .5 1 L"),
           ("WIDTH", "Chorus width and spread; at the top it feeds back.", "FX 1.WIDTH .3 0 1 L; AMP.SPREAD .4 0 1 L; FX 1.MIX .5 .2 1 L; FX 1.DEPTH .3 .3 1 L; FX 1.FEEDBACK .4 .7 1 SL"),
           ("STRETCH", "The patch's envelopes stretch into slurred swells.", "SRC.MORPH .6 0 1 L; AMP.ATTACK .3 .6 1 SL; AMP.RELEASE .3 .5 1 S")]))

    # ------------------------------------------------------------------------------------------------ PLUCKS (8)
    a(P("CH NYLON", "KS PLUCK", "KEYS", kind="arp", slots={"SHP": ("FILTER", FL("LP", cut=0.7, reso=0.05, key=0.6, vel=0.3)),
                                                         "FX1": ("DELAY", DLY("1/8D", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("PLATE", size=0.5, mix=0.15))},
        rows=[RND, ["AMP ENV", "PITCH", 0.0]], summary="The plain Karplus-Strong pluck from Plaits' string model, a ping-pong echo and a plate.",
        k=[("MATERIAL", "Nylon at 0, steel by the middle, an inharmonic metal string at the top.", "SRC.HARMO .4 0 1 L; SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("DECAY", "A short pluck to a long ring.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .4 .2 1 S; AMP.DECAY .3 .3 1 L"),
           ("ECHO", "The echo grows; at the top it runs away.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .45 .55 1 SL; FX 2.MIX .2 .2 1 L"),
           ("BEND", "A small bend on each note, then a pitch scatter.", "ROW @2 .04 .2 1 L; ROW @1 .06 .6 1 SL; SHP.DRIVE .4 .4 1 L; SHP.RESO .3 .7 1 SL")]))
    a(P("CH NYLON", "NYLON", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.6, reso=0.05, key=0.6, vel=0.5)),
                                                         "FX1": ("CHORUS", CHO(0.15, "CHORUS", 0.25, 0.35, 0.8)), "FX2": ("REVERB", REV("HALL", size=0.55, mix=0.18))},
        edit={"SRC": {"HARMO": 0.25, "TIMBRE": 0.25}}, rows=[RND], summary="A nylon guitar for the chord layer: Plaits' string model, a light chorus and a small hall.",
        k=[("FINGER", "The thumb at 0, the nail at the top.", "SRC.TIMBRE .4 0 1 L; SHP.CUTOFF .3 0 1 L; SHP.VEL AMT .3 .3 1 L"),
           ("STRUM", "A wider section, like a 12-string at the top.", "AMP.SPREAD .4 0 1 L; FX 1.DEPTH .4 .2 1 L; FX 1.MIX .4 .3 1 L"),
           ("BODY", "More room and a longer ring.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .3 .3 1 L; SRC.MORPH .3 0 1 L"),
           ("FRET", "Fret buzz, then a scattered pitch.", "SRC.HARMO .3 .3 1 L; ROW @1 .05 .6 1 SL; SHP.DRIVE .4 .5 1 L")]))
    a(P("CH KOTO", "KOTO", "KEYS", kind="arp", move="medium", edit={"SHP": {"FINE": -0.2}}, slots={"FX1": ("DELAY", DLY("1/4", fb=0.25, mix=0.15, mode="MONO")), "FX2": ("REVERB", REV("HALL", size=0.65, mix=0.2))},
        rows=[RND], summary="A koto: Braids' plucked string into Rings, a mono echo and a hall. Pairs with the chord layer's PENT MIN.",
        k=[("PLECTRUM", "A soft pick at 0, a hard, bright one at the top.", "SRC.TIMBRE .4 0 1 L; SRC.COLOR .3 0 1 L; SHP.BRIGHT .3 .3 1 L"),
           ("BEND", "A bend into each note, deeper towards the top.", "SRC.AD>PTCH .3 0 1 L; SRC.AD DEC .3 .2 1 L; SHP.POSITION .3 .5 1 L"),
           ("SPACE", "Echo and hall grow; at the top the echo runs on.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 1.FEEDBACK .45 .6 1 SL"),
           ("SNAP", "A harder snap, then a crushed edge.", "SHP.DAMPING -.3 .3 1 L; SRC.SIGN .4 .6 1 SL; ROW @1 .05 .75 1 SL; SHP.STRUCT .3 .5 1 L")]))
    a(P("CH HARP", "SYMPATHY", "KEYS", kind="chords", move="medium", voices=4, slots={"FX1": ("REVERB", REV("HALL", size=0.75, mix=0.25))},
        edit={"SHP": {"MODEL": "SYMPATH", "FINE": 0.0}}, rows=[RND], summary="A harp-sitar: Braids' pluck into Rings' sympathetic strings, which ring on round each note.",
        k=[("STRINGS", "Fewer, darker strings at 0, a bright ringing cloud at the top.", "SHP.STRUCT .3 0 1 L; SHP.BRIGHT .3 0 1 L; SHP.POSITION .3 .5 1 L"),
           ("RING", "Short to long rings.", "SHP.DAMPING .4 0 1 L; AMP.RELEASE .3 .2 1 S; SRC.AD DEC .3 .3 1 L"),
           ("HALL", "The hall opens.", "FX 1.MIX .4 0 1 L; FX 1.SIZE .2 .3 1 L; FX 1.PRE .3 .5 1 L"),
           ("BUZZ", "A harsher pluck, then a scattered pitch.", "SRC.TIMBRE .4 .2 1 L; SRC.COLOR .3 .3 1 L; ROW @1 .05 .7 1 SL")]))
    a(P("CH VIBES", "WEST PLUCK", "KEYS", kind="arp", move="medium", slots={"MODA": ("PEAKS", PK(k1=0.3, k2=0.0, func="LFO")),
                                                                         "FX1": ("DELAY", DLY("1/8", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("PLATE", size=0.5, mix=0.15))},
        edit={"SRC": {"LPG": "ON", "DECAY": 0.35, "COLOUR": 0.5}}, rows=[["A PEAKS", "SRC.TIMBRE", 0.0]],
        summary="A west-coast pluck: Plaits' 2-op FM through its own low-pass gate, a ping echo and a plate.",
        k=[("COLOUR", "From a soft bongo to a bright, ringing strike.", "SRC.COLOUR .4 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.HARMO .2 .4 1 L"),
           ("DECAY", "Short gates to long rings.", "SRC.DECAY .5 0 1 L; AMP.RELEASE .3 .3 1 S; AMP.DECAY .3 .3 1 L"),
           ("ECHO", "The echo grows; at the top it runs on.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .45 .55 1 SL; FX 2.MIX .2 .2 1 L"),
           ("FM", "More feedback, then Peaks' LFO bends the timbre; chaotic at the top.", "SRC.MORPH .4 0 1 L; ROW @1 .4 .4 1 SL; MOD A.K1 .4 .6 1 SL")]))
    a(P("CH SYNTH PLUCK", "SYNTH PLUCK", "KEYS", kind="arp", rows=[RND],
        summary="The everyday dance pluck for the arpeggiator: a saw through a snapping low-pass, an echo and a hall.",
        k=[("SNAP", "A soft pluck at 0, a hard, resonant snap at the top.", "SHP.ENV AMT .4 0 1 L; SHP.RESO .3 .3 1 L; SHP.CUTOFF .2 0 1 L"),
           ("LENGTH", "Short to long notes.", "AMP.DECAY .4 0 1 L; AMP.RELEASE .3 .2 1 S; SHP.F DEC .3 0 1 L"),
           ("SPACE", "Echo and hall grow; at the top the echo runs on.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 1.FEEDBACK .45 .6 1 SL"),
           ("GRIT", "Drive, then a scattered pitch and a crushed edge.", "SHP.DRIVE .5 0 1 L; ROW @1 .05 .6 1 SL; SRC.BITS -.5 .9 1 T")]))
    a(P("CH NYLON", "PIZZICATO", "KEYS", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.55, reso=0.05, key=0.7, vel=0.3)),
                                                             "FX1": ("CHORUS", CHO(0.3, "CHORUS", 0.25, 0.4, 0.8)), "FX2": ("REVERB", REV("HALL", size=0.75, mix=0.25))},
        edit={"SRC": {"MORPH": 0.2}}, rows=[RND], summary="Pizzicato strings for the chord layer: short string plucks, a section chorus and a hall.",
        k=[("BOW", "A soft pluck at 0, a wiry snap at the top.", "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SRC.HARMO .3 .5 1 L"),
           ("SECTION", "One player to a wide section.", "AMP.SPREAD .4 0 1 L; FX 1.DEPTH .3 .2 1 L; FX 1.MIX .3 .3 1 L"),
           ("HALL", "The hall opens.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; FX 2.PRE .3 .5 1 L"),
           ("PLUCK", "Short plucks to a ringing harp, then a scattered pitch.", "SRC.MORPH .5 0 1 L; AMP.RELEASE .3 .3 1 S; ROW @1 .05 .8 1 SL")]))
    a(P("LD SQUARE", "CHIP ARP", "KEYS", kind="arp", move="medium", mode="POLY", voices=6,
        slots={"SHP": ("FILTER", FL("LP", cut=0.85, reso=0.05, key=0.5)), "FX1": ("DELAY", DLY("1/16", fb=0.3, mix=0.18))},
        edit={"SRC": {"MODEL": "CHIPTUNE", "HARMO": 0.5, "TIMBRE": 0.3, "MORPH": 0.3}, "AMP": {"ATTACK": 0.0, "DECAY": 0.35, "SUSTAIN": 0.3, "RELEASE": 0.2}},
        summary="Game-music sparkle: Plaits' chiptune model and a fast ping echo.",
        k=[("PULSE", "A wide square at 0, a thin pulse at the top.", "SRC.MORPH .5 0 1 L; SRC.TIMBRE .2 .3 1 L; SHP.CUTOFF .2 0 1 L"),
           ("ARP", "The model's own arpeggio speeds up and widens.", "SRC.HARMO .4 0 1 L; SRC.TIMBRE .3 .3 1 L; AMP.DECAY .2 .5 1 L"),
           ("ECHO", "The echo grows; at the top it runs on.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .45 .55 1 SL; AMP.RELEASE .2 .5 1 L"),
           ("BITS", "Drive, then a glitch.", "SHP.DRIVE .5 0 1 L; SRC.ENV>FM .3 .6 1 SL; SHP.RESO .3 .7 1 SL")]))

    # ------------------------------------------------------------------------------------------------ BELLS AND MALLETS (7)
    a(P("CH MARIMBA", "MARIMBA", "KEYS", kind="arp", rows=[["LFO 2", "AMP.LEVEL", 0.0]], lfo={"SHAPE 2": "SQUARE", "RATE 2": 0.6, "SYNC 2": "1/16"},
        summary="A wooden marimba from Plaits' modal model, a low-pass and a small room.",
        k=[("MALLET", "Soft yarn at 0, hard rubber at the top.", "SRC.TIMBRE .4 0 1 L; SHP.CUTOFF .3 0 1 L; SHP.VEL AMT .3 .3 1 L"),
           ("BAR", "Wood at 0, a hint of metal at the top.", "SRC.HARMO .3 0 1 L; SRC.MORPH .2 .3 1 L; AMP.DECAY .2 .5 1 L"),
           ("ROOM", "The room grows and the bars ring longer.", "FX 1.MIX .3 0 1 L; FX 1.SIZE .2 .3 1 L; SRC.MORPH .3 .2 1 L"),
           ("ROLL", "A tremolo roll at 1/16, then an S&H flutter.", "ROW @1 .6 .2 1 L; LFO.RATE 2 .3 .6 1 SL; SHP.RESO .3 .7 1 SL")]))
    a(P("CH VIBES", "VIBES", "KEYS", kind="chords", rows=[["LFO 1", "AMP.LEVEL", 0.0], RND], lfo={"SHAPE 1": "SINE", "RATE 1": 0.4},
        edit={"FX1": {"WIDTH": 0.0}},   # (round 2: a vibraphone's motor is one sound; the vibrato's two sides swinging apart left the left and right unrelated, hollow in mono)
        summary="Jazz vibes: a 2-op FM bar, the motor's tremolo on K2, chorus and a hall.",
        k=[("MALLET", "Soft at 0, a hard strike at the top.", "SRC.TIMBRE .35 0 1 L; SRC.ENV>TIMB .3 .2 1 L; AMP.VEL AMT .2 .3 1 L"),
           ("MOTOR", "The motor's tremolo, slow to fast.", "ROW @1 .5 0 1 L; LFO.RATE 1 .5 .2 1 L; AMP.SPREAD .3 .3 1 L"),
           ("PEDAL", "The pedal down: the bars ring on.", "AMP.RELEASE .45 0 1 S; AMP.SUSTAIN .3 .3 1 L; FX 2.MIX .3 .2 1 L"),
           ("WARBLE", "A wider chorus, then a scattered pitch.", "FX 1.MIX .3 0 1 L; FX 1.DEPTH .4 .3 1 L; ROW @2 .05 .7 1 SL")]))
    a(P("CH MUSIC BOX", "KALIMBA", "KEYS", kind="arp", slots={"SHP": ("FILTER", FL("LP", cut=0.6, reso=0.05, key=0.7)),
                                                            "FX1": ("DELAY", DLY("1/4D", fb=0.25, mix=0.15)), "FX2": ("REVERB", REV("HALL", size=0.7, mix=0.2))},
        edit={"SRC": {"HARMO": 0.45, "MORPH": 0.3, "OCTAVE": 0}}, summary="A physical-model thumb piano: Plaits' modal tine, a dotted echo and a hall.",
        k=[("TINE", "A soft tine at 0, a bright metal one at the top.", "SRC.HARMO .25 0 1 L; SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .25 .2 1 L"),
           ("RING", "Short to long rings.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .3 .2 1 S; AMP.DECAY .3 .3 1 L"),
           ("SPACE", "Echo and hall grow.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .4 1 L; FX 1.FEEDBACK .4 .7 1 SL"),
           ("BUZZ", "Rattling tines at the top.", "SHP.DRIVE .5 .3 1 L; SHP.GAIN .4 .5 1 L; SHP.RESO .3 .6 1 SL")]))
    a(P("CH MARIMBA", "MBIRA", "KEYS", kind="arp", move="medium", slots={"FX1": ("CHORUS", CHO(0.25, "CHORUS", 0.2, 0.35, 0.7)), "FX2": ("REVERB", REV("HALL", size=0.7, mix=0.2))},
        edit={"SRC": {"HARMO": 0.5}, "SHP": {"SAT": "FOLD", "GAIN": 0.3}}, rows=[["LFO 3", "PITCH", 0.0], RND], lfo={"SHAPE 3": "DRIFT", "RATE 3": 0.2},
        summary="A buzzier, longer thumb piano: the bottle-cap buzz of a real mbira from the filter's fold.",
        k=[("TINE", "Soft tines at 0, bright metal at the top.", "SRC.HARMO .3 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .2 .2 1 L"),
           ("BUZZ", "The buzz grows.", "SHP.DRIVE .4 0 1 L; SHP.GAIN .4 .2 1 L; SHP.AUDIO FM .3 .6 1 SL"),
           ("SPACE", "Chorus and hall grow.", "FX 1.MIX .3 0 1 L; FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .4 1 L"),
           ("DRIFT", "A slow pitch drift, then a scatter.", "ROW @1 .03 0 1 L; AMP.SPREAD .4 .2 1 L; ROW @2 .05 .7 1 SL")]))
    a(P("CH GLASS BELL", "DX BELL", "KEYS", kind="chords", slots={"FX1": ("CHORUS", CHO(0.25, "CHORUS", 0.2, 0.35, 0.8)), "FX2": ("REVERB", REV("HALL", size=0.8, mix=0.25))},
        edit={"SRC": {"MODEL": "6OP FM 3", "HARMO": 0.03}}, summary="The classic FM bell from Plaits' 6-op, chorus and a hall.",
        k=[("STRIKE", "A soft strike at 0, a bright clang at the top.", "SRC.TIMBRE .4 0 1 L; SRC.ENV>TIMB .3 .2 1 L; AMP.VEL AMT .2 .3 1 L"),
           ("RING", "Short to long rings.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .4 .2 1 S; AMP.DECAY .3 .3 1 L"),
           ("HALL", "The hall grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; FX 1.MIX .3 .3 1 L"),
           ("CHIME", "Near the top it flips to the neighbouring patch.", "SRC.HARMO .04 .85 1 T; SRC.ENV>FM .3 .6 1 SL; FX 1.FEEDBACK .3 .7 1 SL")]))
    a(P("FX CHIMES", "GAMELAN", "KEYS", kind="arp", move="medium", slots={"FX1": ("DELAY", DLY("1/4", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("HALL", size=0.8, mix=0.25))},
        edit={"SRC": {"HARMO": 0.75}}, rows=[["LFO 3", "PITCH", 0.0]], lfo={"SHAPE 3": "SINE", "RATE 3": 0.35},
        summary="Gamelan bells: Plaits' modal model, inharmonic, a quarter echo and a temple hall. (No Marbles in FM1 Rack: no pattern of its own.)",
        k=[("METAL", "A soft gong at 0, bright inharmonic metal at the top.", "SRC.HARMO .2 0 1 L; SRC.TIMBRE .35 0 1 L; SRC.ENV>TIMB .3 .3 1 L"),
           ("RING", "Short to long rings.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .4 .2 1 S; AMP.DECAY .3 .3 1 L"),
           ("TEMPLE", "Echo and hall grow.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; FX 1.FEEDBACK .4 .7 1 SL"),
           ("BEAT", "The beating pairs of gamelan tuning.", "AMP.SPREAD .5 0 1 L; ROW @1 .04 .2 1 L; LFO.RATE 3 .4 0 1 L")]))
    a(P("CH MUSIC BOX", "MUSIC BOX", "KEYS", kind="arp", slots={"SHP": ("FILTER", FL("HP", cut=0.15, reso=0.05, key=0.3)), "FX2": ("REVERB", REV("PLATE", size=0.5, mix=0.2))},
        edit={"SRC": {"OCTAVE": 2}}, rows=[["LFO 3", "PITCH", 0.0], RND], lfo={"SHAPE 3": "SINE", "RATE 3": 0.1},
        summary="A music box: Plaits' modal comb, high and bright, the spring winding down on K2.",
        k=[("COMB", "A soft comb at 0, a bright, tinkling one at the top.", "SRC.TIMBRE .35 0 1 L; SRC.HARMO .25 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("WIND", "A slow wow, as if the spring runs down.", "ROW @1 .04 0 1 L; LFO.RATE 3 .3 .3 1 L; AMP.RELEASE .2 .3 1 L"),
           ("ROOM", "The plate grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; FX 1.MIX .3 .3 1 L"),
           ("RUST", "A broken box at the top.", "ROW @2 .06 .4 1 SL; SHP.RESO .4 .5 1 L; SRC.MORPH .3 .6 1 SL")]))

    # ------------------------------------------------------------------------------------------------ BASSES (7)
    a(P("BS PICKED", "DX BASS", "BASS", mode="MONO", slots={"FX2": ("REVERB", REV("PLATE", size=0.35, mix=0.06))},
        edit={"SRC": {"MODEL": "6OP FM 1", "HARMO": 0.4844}}, summary="The 80s FM bass from Plaits' 6-op (patch 16 of bank 1: a bright pluck that settles round), a low-pass and a touch of plate.",   # (round 11: patch 17 stayed bright and noisy, centroid 2.6 kHz at C2)
        k=[("PUNCH", "Round at 0, a punchy attack by the middle, a bright pluck at the top.", "SRC.TIMBRE .35 0 1 L; SRC.ENV>TIMB .3 .2 1 L; SHP.CUTOFF .3 0 1 L"),
           ("SLAP", "Velocity bites, then a metallic slap at the top.", "SHP.VEL AMT .4 0 1 L; SRC.ENV>FM .3 .5 1 SL; AMP.VEL AMT .2 .3 1 L"),
           ("GLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.DECAY .2 .4 1 L"),
           ("GROWL", "Drive, resonance and the patch's growl.", "SHP.DRIVE .5 0 1 L; SHP.RESO .3 .3 1 L; SRC.MORPH .3 .5 1 L")]))
    a(P("BS SOFT KEYS", "RUBBER BASS", "BASS", mode="MONO", move="medium", slots={"MODA": ("PEAKS", PK(k1=0.15, k2=0.4, func="ENV")), "FX2": ("REVERB", REV("PLATE", size=0.35, mix=0.06))},
        edit={"SRC": {"LPG": "ON", "DECAY": 0.45, "COLOUR": 0.4}}, rows=[["A PEAKS", "SRC.HARMO", 0.0]],
        summary="A low-pass-gate bass: soft, round and bouncing, from Plaits' waveshaper through its own gate.",
        k=[("TONE", "Round at 0, brighter and edged at the top.", "SRC.TIMBRE .35 0 1 L; SRC.COLOUR .35 0 1 L; SHP.CUTOFF .25 .2 1 L"),
           ("BOUNCE", "The gate rings longer and Peaks bounces the harmonics.", "SRC.DECAY .4 0 1 L; ROW @1 .4 .2 1 L; MOD A.K2 .3 .4 1 L"),
           ("GLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.DECAY .2 .4 1 L"),
           ("FOLD", "Folded and nasty at the top.", "SRC.MORPH .5 0 1 L; SRC.HARMO .3 .4 1 L; SHP.DRIVE .4 .6 1 SL")]))
    a(P("BS FINGER", "FINGER BASS", "BASS", mode="MONO", summary="A played electric bass from Plaits' string model, for the bass MIDI channel.",
        k=[("PLUCK", "The thumb at 0, a pick at the top.", "SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .3 0 1 L; SHP.VEL AMT .3 .3 1 L"),
           ("SUSTAIN", "Short to long notes.", "SRC.MORPH .4 0 1 L; AMP.SUSTAIN .3 0 1 L; AMP.RELEASE .2 .3 1 L"),
           ("SLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.DECAY .2 .3 1 L; AMP.VEL AMT .2 .3 1 L"),
           ("FRET", "Fret buzz and drive.", "SRC.HARMO .3 .2 1 L; SHP.DRIVE .5 .2 1 L; SHP.RESO .3 .5 1 L")]))
    a(P("BS ROUND SUB", "VCF BASS", "BASS", mode="LEGATO", slots={"MODA": ("PEAKS", PK(k1=0.1, k2=0.3, func="ENV")), "FX2": ("REVERB", REV("PLATE", size=0.35, mix=0.06))},
        rows=[["A PEAKS", "SRC.TIMBRE", 0.0]], summary="Plaits' own analogue bass: its low-pass with Peaks' envelope for the squelch.",
        k=[("CUTOFF", "Dark at 0, open at the top.", "SRC.TIMBRE .4 0 1 L; SRC.ENV>TIMB .3 .2 1 L; SHP.CUTOFF .25 .2 1 L"),
           ("SQUELCH", "Resonance and Peaks' envelope on every note.", "SRC.HARMO .4 0 1 L; ROW @1 .45 .1 1 L; MOD A.K2 .3 .3 1 L"),
           ("GLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.DECAY .2 .4 1 L"),
           ("SUB", "From the sub to a square, edged wave.", "SRC.MORPH .5 0 1 L; SHP.DRIVE .4 .4 1 L; SHP.RESO .3 .6 1 SL")]))
    a(P("BS SUB BOOM", "808 BOOM", "BASS", mode="MONO", move="medium", summary="Plaits' kick played as a tuned 808 bass. Check the tuning C1 to C3.",
        edit={"SHP": {"SAT": "SOFT"}},
        k=[("PUNCH", "The click and the pitch drop of the attack.", "SRC.TIMBRE .35 0 1 L; SRC.HARMO .3 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("SLIDE", "808 slides; long ones at the top.", "AMP.GLIDE .6 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.DECAY .2 .3 1 L"),
           ("TAIL", "Short to long tails.", "SRC.MORPH .4 0 1 L; AMP.RELEASE .3 .2 1 S; AMP.SUSTAIN .2 .4 1 L"),
           ("DIST", "Drive, then a clipped trap bass.", "SHP.DRIVE .5 0 1 L; SHP.GAIN .4 .4 1 L; SHP.RESO .2 .6 1 SL")]))
    a(P("FX SPEAK", "YOI BASS", "BASS", mode="MONO", move="bold", slots={"SHP": ("FILTER", FL("LP", cut=0.6, reso=0.15, key=0.5)), "FX1": (None, {}), "MODA": (None, {})},
        edit={"SRC": {"OCTAVE": -1}}, rows=[["LFO 2", "SRC.MORPH", 0.0]], lfo={"SHAPE 2": "SINE", "RATE 2": 0.5, "SYNC 2": "1/8"},
        summary="A talking bass from Plaits' speech model; nothing else in either bank has SPEECH as a bass.",
        k=[("VOWEL", "The vowel moves from a dark oo to a bright ee.", "SRC.MORPH .4 0 1 L; SRC.TIMBRE .35 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("TALK", "Yoi-yoi at the middle, chatter at the top.", "ROW @1 .5 0 1 L; LFO.RATE 2 .4 .5 1 SL; SRC.HARMO .2 .6 1 SL"),
           ("GLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.DECAY .2 .4 1 L"),
           ("GROWL", "Drive and resonance.", "SHP.DRIVE .5 0 1 L; SHP.RESO .4 .3 1 L; SHP.GAIN .3 .6 1 SL")]))
    a(P("BS PULSE", "CHIP BASS", "BASS", mode="LEGATO", edit={"SRC": {"MODEL": "CHIPTUNE", "HARMO": 0.0, "TIMBRE": 0.0, "MORPH": 0.5}},
        summary="A square bass for chip and synth-pop, from Plaits' chiptune model.",
        k=[("PULSE", "A square at 0, a thin pulse at the top.", "SRC.MORPH .5 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.RESO .2 .5 1 L"),
           ("OCTAVES", "The model's octave stack.", "SRC.HARMO .4 0 1 T; SRC.TIMBRE .2 .5 1 L; AMP.DECAY .2 .3 1 L"),
           ("GLIDE", "Notes slide into each other.", "AMP.GLIDE .5 0 1 L; AMP.RELEASE .2 .3 1 L; AMP.SUSTAIN .2 .3 1 L"),
           ("CRUNCH", "Drive, then a crunch at the top.", "SHP.DRIVE .5 0 1 L; SRC.ENV>FM .3 .6 1 SL; SHP.GAIN .3 .5 1 L")]))

    # ------------------------------------------------------------------------------------------------ PADS (5)
    a(P("PD WARM STRINGS", "STRING MACH", "PAD", kind="chords", slots={"SHP": ("FILTER", FL("LP", cut=0.65, reso=0.1, key=0.5)),
                                                                     "FX1": ("CHORUS", CHO(0.45, "CHORUS", 0.3, 0.55, 0.85)), "FX2": ("REVERB", REV("HALL", size=0.8, mix=0.3))},
        rows=[["LFO 1", "SHP.CUTOFF", 0.0], ["LFO 3", "PITCH", 0.0]], lfo={"SHAPE 1": "SINE", "RATE 1": 0.2, "SHAPE 3": "DRIFT", "RATE 3": 0.15},
        summary="The Solina string machine Phase 2 cannot make: Plaits' string machine, an ensemble chorus and a hall.",
        k=[("ENSEMBLE", "From organ-like to a full string machine.", "SRC.MORPH .4 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .25 .2 1 L"),
           ("SWIRL", "The ensemble swirls faster and the filter breathes.", "FX 1.RATE .4 0 1 L; FX 1.DEPTH .3 .2 1 L; ROW @1 .3 .3 1 L; LFO.RATE 1 .3 .6 1 SL"),
           ("HALL", "The hall grows and the notes hang on.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; AMP.RELEASE .3 .4 1 S; FX 1.FEEDBACK .4 .7 1 SL"),
           ("AGE", "A drifting, tired machine.", "ROW @2 .03 0 1 L; SHP.DRIVE .4 .3 1 L; AMP.SPREAD .3 .4 1 L")]))
    a(P("PD AMBIENT WASH", "SWARM", "PAD", kind="chords", move="medium", slots={"SHP": ("FILTER", FL("LP", cut=0.6, reso=0.1, key=0.5)), "MODA": ("TIDES", TD("LOOP", f=0.15, rng="LO"))},
        rows=[["A TIDES", "SRC.HARMO", 0.0]], summary="A supersaw-like swarm from Plaits, a slow Tides loop, chorus and a hall.",
        k=[("DENSITY", "Thin to thick.", "SRC.TIMBRE .4 0 1 L; SRC.MORPH .3 0 1 L; SHP.CUTOFF .25 .2 1 L"),
           ("SPREAD", "The swarm scatters; a buzzing cloud at the top.", "SRC.HARMO .3 0 1 L; ROW @1 .3 .2 1 L; MOD A.FREQ .3 .4 1 L"),
           ("HALL", "The hall grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; AMP.RELEASE .3 .4 1 S; FX 1.FEEDBACK .4 .7 1 SL"),
           ("BITE", "Resonance and drive.", "SHP.RESO .4 0 1 L; SHP.DRIVE .4 .3 1 L; SHP.AUDIO FM .3 .7 1 SL")]))
    a(P("FX CHORD DRIFT", "CHORD PAD", "PAD", move="subtle", slots={"SHP": ("FILTER", FL("LP", cut=0.65, reso=0.1, key=0.5))},
        summary="One key, one chord: Plaits' chord model, chorus and a hall. Keep the chord layer off with it.",
        k=[("CHORD", "Steps through the chord types, each landing clean.", "SRC.HARMO .5 0 1 T; SHP.CUTOFF .2 .2 1 L; AMP.SPREAD .2 .3 1 L"),
           ("VOICING", "The chord's inversion.", "SRC.TIMBRE .5 0 1 L; FX 1.DEPTH .2 .3 1 L; AMP.VEL AMT .2 .4 1 L"),
           ("WAVE", "From strings to the wavetable voices.", "SRC.MORPH .5 0 1 L; SHP.RESO .2 .5 1 L; SHP.DRIVE .3 .6 1 SL"),
           ("SPACE", "Chorus and hall grow.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; FX 1.MIX .3 0 1 L; AMP.RELEASE .3 .4 1 S")]))
    a(P("PD CHOIR", "VOX CHOIR", "PAD", kind="chords", rows=[["LFO 1", "SRC.MORPH", 0.0], RND], lfo={"SHAPE 1": "SINE", "RATE 1": 0.15},
        summary="A choir from Plaits' formant model, breathing on an LFO, chorus and a hall.",
        k=[("VOWEL", "The vowel opens from oo to ah.", "SRC.MORPH .4 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.HARMO .2 .4 1 L"),
           ("BREATH", "The vowel breathes, faster at the top.", "ROW @1 .3 0 1 L; LFO.RATE 1 .4 .3 1 L; AMP.ATTACK .2 .4 1 L"),
           ("HALL", "The hall grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; AMP.RELEASE .3 .4 1 S"),
           ("CHOIR", "A wider choir, then a scattered pitch.", "AMP.SPREAD .4 0 1 L; FX 1.DEPTH .3 .2 1 L; ROW @2 .05 .7 1 SL")]))
    a(P("PD ANALOG", "PD PAD", "PAD", kind="chords", move="medium", slots={"MODA": ("TIDES", TD("LOOP", f=0.15, rng="LO"))},
        edit={"SRC": {"MODEL": "PHASE D", "HARMO": 0.4, "TIMBRE": 0.15, "MORPH": 0.3}}, rows=[["A TIDES", "SRC.MORPH", 0.0]],
        summary="A warm, slowly reshaping phase-distortion pad (a CZ), a slow Tides loop, chorus and a hall.",
        k=[("PHASE", "Soft to bright.", "SRC.TIMBRE .4 0 1 L; SRC.HARMO .3 0 1 L; AMP.ATTACK .2 .5 1 L"),
           ("TIDE", "Tides moves the wave further and faster.", "ROW @1 .4 0 1 L; MOD A.FREQ .4 .3 1 L; MOD A.SHAPE .3 .5 1 L"),
           ("HALL", "The hall grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; AMP.RELEASE .3 .4 1 S; FX 1.FEEDBACK .4 .7 1 SL"),
           ("EDGE", "A harder edge.", "SRC.MORPH .4 0 1 L; SRC.ENV>TIMB .3 .4 1 L; SRC.ENV>FM .3 .7 1 SL")]))

    # ------------------------------------------------------------------------------------------------ LEADS (4)
    a(P("LD REED", "TALK LEAD", "LEAD", mode="LEGATO", move="medium", slots={"FX1": ("DELAY", DLY("1/8D", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("HALL", size=0.7, mix=0.2))},
        rows=[["LFO 2", "SRC.MORPH", 0.0]], lfo={"SHAPE 2": "SINE", "RATE 2": 0.45},
        summary="A talk-box lead from Plaits' formant model, a ping echo and a hall.",
        k=[("VOWEL", "The vowel opens.", "SRC.TIMBRE .4 0 1 L; SRC.MORPH .3 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("TALK", "It talks; chatter at the top.", "ROW @1 .5 0 1 L; LFO.RATE 2 .4 .4 1 L; SRC.HARMO .2 .6 1 SL"),
           ("SPACE", "Echo and hall grow.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .4 .5 1 SL; FX 2.MIX .3 0 1 L"),
           ("BITE", "Drive and a harder edge.", "SHP.DRIVE .5 0 1 L; SHP.RESO .3 .3 1 L; SRC.HARMO .2 .2 1 L")]))
    a(P("LD WHISTLE", "FM LEAD", "LEAD", mode="LEGATO", move="medium", slots={"FX1": ("DELAY", DLY("1/4", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("PLATE", size=0.5, mix=0.15))},
        edit={"SRC": {"HARMO": 0.43}},   # (round 10: 0.5 sat on Plaits' 2.02 step, a sharp, beating octave; 0.43 measured closest to in tune, within 5 cents)
        rows=[["LFO 3", "PITCH", 0.0]], lfo={"SHAPE 3": "SINE", "RATE 3": 0.5},
        summary="The bright FM solo: Plaits' 2-op, a delayed vibrato, an echo and a plate.",
        k=[("INDEX", "Soft at 0, bright at the top.", "SRC.TIMBRE .4 0 1 L; SRC.ENV>TIMB .3 .2 1 L; SRC.HARMO .2 .5 1 L"),
           ("VIBRATO", "A vibrato fades in.", "ROW @1 .03 0 1 L; LFO.RATE 3 .3 .4 1 L; AMP.GLIDE .3 .5 1 L"),
           ("SPACE", "Echo and plate grow.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 1.FEEDBACK .4 .6 1 SL"),
           ("SCREAM", "A screaming feedback lead at the top.", "SRC.MORPH .5 0 1 L; SRC.ENV>FM .3 .6 1 SL; AMP.VEL AMT .2 .3 1 L")]))
    a(P("LD SQUARE", "DUO LEAD", "LEAD", mode="LEGATO", slots={"FX2": ("REVERB", REV("HALL", size=0.65, mix=0.18))},
        edit={"SRC": {"MODEL": "PAIR VA", "HARMO": 0.35, "TIMBRE": 0.4, "MORPH": 0.2}}, rows=[["LFO 3", "PITCH", 0.0]], lfo={"SHAPE 3": "SINE", "RATE 3": 0.5},
        summary="A warm two-oscillator lead from Plaits' paired VA, an echo and a hall.",
        k=[("DETUNE", "Two oscillators drift apart.", "SRC.HARMO .3 0 1 L; SRC.TIMBRE .3 0 1 L; SHP.CUTOFF .2 .3 1 L"),
           ("VIBRATO", "A vibrato fades in.", "ROW @1 .03 0 1 L; LFO.RATE 3 .3 .4 1 L; AMP.GLIDE .3 .5 1 L"),
           ("SPACE", "Echo and hall grow.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .4 .5 1 SL; FX 2.MIX .3 0 1 L"),
           ("SYNC", "Hard and tearing at the top.", "SRC.MORPH .6 0 1 L; SHP.DRIVE .4 .4 1 L; SHP.RESO .3 .6 1 SL")]))
    a(P("LD SQUARE", "CHIP LEAD", "LEAD", mode="LEGATO", slots={"FX1": ("DELAY", DLY("1/8", fb=0.3, mix=0.18))},
        edit={"SRC": {"MODEL": "CHIPTUNE", "HARMO": 0.0, "TIMBRE": 0.0, "MORPH": 0.4}}, rows=[["LFO 3", "PITCH", 0.0]], lfo={"SHAPE 3": "SINE", "RATE 3": 0.55},
        summary="A square lead from Plaits' chiptune model, a delayed vibrato and an echo.",
        k=[("PULSE", "A square at 0, a thin pulse at the top.", "SRC.MORPH .5 0 1 L; SHP.CUTOFF .25 0 1 L; SHP.RESO .2 .5 1 L"),
           ("VIBRATO", "A vibrato fades in.", "ROW @1 .03 0 1 L; LFO.RATE 3 .3 .4 1 L; AMP.GLIDE .3 .5 1 L"),
           ("ECHO", "The echo grows.", "FX 1.MIX .4 0 1 L; FX 1.FEEDBACK .4 .5 1 SL; AMP.RELEASE .2 .5 1 L"),
           ("ARP", "The model's own arpeggio comes in near the top.", "SRC.TIMBRE .5 .6 1 T; SRC.HARMO .3 .6 1 T; SHP.DRIVE .3 .3 1 L")]))

    # ------------------------------------------------------------------------------------------------ TEXTURES (6)
    a(P("FX RAIN", "DROPLETS", "FX", kind="chords", move="medium", edit={"SRC": {"MORPH": 0.8, "OCTAVE": 2}},
        summary="Pitched droplets from Plaits' particle model (kept tonal: the band-pass end of MORPH), an echo and a hall.",
        k=[("DENSITY", "Sparse to dense.", "SRC.TIMBRE .4 0 1 L; AMP.SPREAD .2 .3 1 L; FX 1.MIX .2 .3 1 L"),
           ("SCATTER", "The pitch scatters; a shower at the top.", "SRC.HARMO .4 0 1 L; FX 1.FEEDBACK .3 .4 1 L; AMP.RELEASE .2 .5 1 L"),
           ("SPACE", "Echo and hall grow.", "FX 1.MIX .3 0 1 L; FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L"),
           ("TONE", "Towards noise at the top.", "SRC.MORPH -.4 .5 1 SL; AMP.VEL AMT .2 .3 1 L; SRC.TIMBRE .2 .7 1 SL")]))
    a(P("PD EVOLVING", "TERRAIN", "FX", kind="chords", move="bold", voices=4, slots={"MODA": ("TIDES", TD("LOOP", f=0.12, rng="LO")), "MODB": ("PEAKS", PK(k1=0.2, func="LFO"))},
        rows=[["A TIDES", "SRC.TIMBRE", 0.0], ["B PEAKS", "SRC.MORPH", 0.0], RND],
        summary="Wave-terrain drift: Plaits' terrain model wandered by Tides and Peaks, chorus and a hall.",
        k=[("LAND", "Steps through the terrains.", "SRC.HARMO .5 0 1 L; SRC.TIMBRE .2 .3 1 L; AMP.ATTACK .2 .5 1 L"),
           ("PATH", "The path wanders further and faster.", "ROW @1 .4 0 1 L; ROW @2 .4 .2 1 L; MOD A.FREQ .3 .4 1 L; MOD B.K1 .3 .5 1 L"),
           ("HALL", "The hall grows.", "FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L; AMP.RELEASE .3 .4 1 S"),
           ("ROUGH", "Chorus feedback, then a scattered pitch.", "FX 1.FEEDBACK .5 .3 1 L; ROW @3 .05 .6 1 SL; FX 1.DEPTH .3 .4 1 L")]))
    a(P("FX RESONATOR", "SITAR DRONE", "FX", move="medium", voices=4, rows=[RND], edit={"SRC": {"HARMO": 0.4266}},   # (round 10: the exciter on the 2:1 step; it sat on a tritone)
        summary="A sitar-like drone under a melody: Plaits' gated FM exciting Rings' strings, a slow Tides loop on the bridge.",
        k=[("JAWARI", "The buzzing bridge.", "SHP.BRIGHT .3 0 1 L; SHP.POSITION .3 0 1 L; SHP.STRUCT .2 .3 1 L"),
           ("TIDE", "Tides moves the bridge faster.", "MOD A.FREQ .4 0 1 L; MOD A.SHAPE .3 .3 1 L; SHP.EXCITE .2 .4 1 L"),
           ("RING", "Longer rings.", "SHP.DAMPING .4 0 1 L; AMP.RELEASE .3 .3 1 S; SHP.MIX .2 .4 1 L"),
           ("BUZZ", "A harsher pluck and a scattered pitch.", "SRC.TIMBRE .4 .2 1 L; SRC.HARMO .3 .4 1 L; ROW @1 .05 .7 1 SL")]))
    a(P("FX DEEP DRONE", "GRID GATE", "FX", move="medium", slots={"MODA": ("GRIDS", {"X": 0.4, "Y": 0.6, "FILL": 0.6, "OUT": "KIT", "CHAOS": 0.1, "DECAY": 0.3})},
        edit={"SRC": {"MODEL": "SUB/", "OCTAVE": 0}},
        rows=[["A GRID", "AMP.LEVEL", 0.0], ["A ACCENT", "SHP.CUTOFF", 0.0]],
        summary="A held chord chopped by Grids' pattern (its level and brightness). FM1 Rack's stand-in for MALLET GRID: Grids can't play notes on its own here.",
        k=[("PATTERN", "Moves round Grids' map.", "MOD A.X .5 0 1 L; MOD A.Y .5 0 1 L; MOD A.DECAY .2 .3 1 L"),
           ("FILL", "More hits; chaos at the top.", "MOD A.FILL .5 0 1 L; MOD A.CHAOS .4 .6 1 SL; ROW @1 .4 0 1 L"),
           ("SPACE", "Chorus and hall grow.", "FX 1.MIX .3 0 1 L; FX 2.MIX .3 0 1 L; FX 2.SIZE .2 .3 1 L"),
           ("METAL", "Brighter and harder.", "ROW @2 .4 0 1 L; SHP.RESO .3 .3 1 L; SHP.DRIVE .4 .5 1 L")]))
    a(P("FX CHIMES", "RANDOM BELLS", "FX", move="subtle", slots={"FX1": ("DELAY", DLY("1/4D", fb=0.3, mix=0.18)), "FX2": ("REVERB", REV("HALL", size=0.8, mix=0.25))},
        rows=[["LFO 2", "SRC.HARMO", 0.0], ["LFO 2", "SRC.TIMBRE", 0.0]], lfo={"SHAPE 2": "S&H", "RATE 2": 0.35, "SYNC 2": "1/8"},
        summary="Generative bells: an S&H LFO steps the modal bell's harmonics and brightness. (No Marbles in FM1 Rack: the stand-in for MARBLE BELLS.)",
        k=[("BELL", "Wood to glass.", "SRC.HARMO .3 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.ENV>TIMB .2 .4 1 L"),
           ("CHANCE", "The steps grow wider.", "ROW @1 .4 0 1 L; ROW @2 .4 .2 1 L; AMP.SPREAD .2 .5 1 L"),
           ("SPACE", "Echo and hall grow.", "FX 1.MIX .4 0 1 L; FX 2.MIX .3 0 1 L; FX 1.FEEDBACK .4 .6 1 SL"),
           ("RATE", "The steps come faster.", "LFO.RATE 2 .5 0 1 L; SRC.MORPH .3 .3 1 L; AMP.RELEASE .2 .5 1 L")]))
    a(P("FX SPEAK", "GHOST VOICE", "FX", kind="chords", move="medium", voices=4,
        slots={"SHP": ("FILTER", FL("BP", cut=0.55, reso=0.3, key=0.4)), "FX1": ("DELAY", DLY("1/2", fb=0.4, mix=0.25, mode="TAPE", WOW=0.2)),
               "FX2": ("REVERB", REV("SHIMMER", size=0.85, mix=0.3, SHIMMER=0.25))}, rows=[RND],
        summary="Half-heard voices in a long tail: Plaits' speech through a band-pass, a tape echo and a shimmer.",
        k=[("WORD", "The words change.", "SRC.MORPH .4 0 1 L; SRC.TIMBRE .3 0 1 L; SRC.HARMO .2 .4 1 L"),
           ("WHISPER", "A narrower, ghostlier band.", "SHP.CUTOFF .3 0 1 L; SHP.RESO .4 .2 1 L; AMP.ATTACK .2 .5 1 L"),
           ("HAUNT", "The echo and shimmer take over.", "FX 1.FEEDBACK .45 .3 1 L; FX 2.SHIMMER .5 0 1 L; FX 2.MIX .3 .2 1 L"),
           ("WARP", "Tape warp and a scattered pitch.", "FX 1.WOW .5 0 1 L; ROW @1 .06 .5 1 SL; SHP.DRIVE .3 .6 1 SL")]))
    L = put_signature(L) if SIGNATURE_ON else L
    L = [liven(q) for q in L] if LIVEN else L
    return L                    # (round 6: the knob fit, knob_fit below, runs after the loudness fit, in presets_bank45.py)


# ===================================================================================================== ROUND 4 (22 Dec 2026)
# Josh picked three of the 18 signature presets as the direction for the banks: SILK STRINGS and PHASE BASS (this firmware) and HALO
# LEAD (FM1 Phase 2). What the three share, and most of this bank lacked, is one living connection that moves the sound while it is
# played, before any knob is touched, and tidy effects. LIVEN applies those rules to every preset here, on top of what it was.
#   BASS  (PHASE BASS): a Peaks envelope struck by each note bends the tone open and lets it fall back; velocity on the filter's
#         envelope; the reverb's low cut high, so the low end stays dry.
#   LEAD  (HALO LEAD): the vibrato waits: Tides, struck by each note, fades the vibrato in after the attack (a lead's own vibrato
#         row is gated by it, or LFO 2 gives one); a little glide; the delay ducked; the reverb with pre-delay and a low cut.
#   PAD   (SILK STRINGS): a slow Peaks LFO swings the tone like an ensemble, each note a little of its own (RANDOM); wide; the
#         reverb with pre-delay and a low cut.
#   KEYS  (plucks, bells, keys; poly, so per voice): each voice's own envelope brightens its strike, a little RANDOM per note.
#   FX    textures keep their own motion; a little RANDOM per note.
# A preset that already has a modulator at work keeps it, and gets only the rest of its rule. A row whose amount is 0 (a knob's to
# raise) is not at work.
LIVEN = True
KNOBFIT_ON = True     # (round 6: presets_knobfit.json, the knob fit; False gives round 5's knobs)
SIGNATURE_ON = True   # (round 5: the signature presets in place of near-duplicates; False gives round 4's bank)
LEAD_TD = ("AR", 0.0, 0.5, 0.6, 0.5, "MID")   # Tides for the vibrato that waits: AR rises while the key is held (about 3 s to full) and stays;
# its TIDE+ output (unipolar: 0 at the note) gates the vibrato. (TIDES, bipolar, is -1 at the note: the vibrato would start full.)


def _tone_dest(q):
    if q["slots"].get("SHP") == "RINGS" and q["cat"] == "KEYS":
        return "SHP.BRIGHT"
    return {"BRAIDS": "SRC.TIMBRE", "PLAITS": "SRC.TIMBRE"}.get(q["slots"].get("SRC"), "SHP.CUTOFF")


def _alive(q):
    return any(r[0][:2] in ("A ", "B ") and abs(r[2]) > 0.001 for r in q["matrix"])


def _mod(q, want, p):
    """a slot holding the modulator wanted (already there, or put in a free slot): its letter, or None"""
    for sid in ("MODA", "MODB"):
        if q["slots"].get(sid) == want:
            return sid[-1]
    for sid in ("MODA", "MODB"):
        if not q["slots"].get(sid):
            q["slots"][sid] = want
            q["p"][sid] = p
            return sid[-1]
    return None


def _fx(q, mod):
    for sid in ("FX1", "FX2"):
        if q["slots"].get(sid) == mod:
            return q["p"].setdefault(sid, {})
    return None


def _row(q, *r):
    if len(q["matrix"]) < 12 and not any(x[0] == r[0] and x[1] == r[1] and abs(x[2]) > 0.001 for x in q["matrix"]):
        q["matrix"].append(list(r))


def liven(q):
    kind = {"BASS": "bass", "LEAD": "lead", "PAD": "pad", "FX": "fx"}.get(q["cat"], "keys")
    tone, alive = _tone_dest(q), _alive(q)
    rev, dly = _fx(q, "REVERB"), _fx(q, "DELAY")
    amp = q["amp"]
    if kind == "bass":
        if not alive:
            m = _mod(q, "PEAKS", PK(0.03, 0.3, "ENV")) if q["slots"].get("MODA") != "PEAKS" or q["p"].get("MODA", {}).get("FUNC") == "ENV" else None
            if m:
                _row(q, f"{m} PEAKS", tone, 0.2)
        if q["slots"].get("SHP") == "FILTER":
            _row(q, "VELO", "SHP.ENV AMT", 0.15)
        if amp.get("MODE") == "LEGATO":
            amp.setdefault("GLIDE", 0.05)
        if rev: rev["LO CUT"] = max(rev.get("LO CUT", 0.0), 0.75)
        if dly: dly["DUCK"] = max(dly.get("DUCK", 0.0), 0.5)
    elif kind == "lead":
        m = _mod(q, "TIDES", TD(*LEAD_TD))
        if m:
            vib = [r for r in q["matrix"] if r[1] == "PITCH" and r[0].startswith("LFO") and abs(r[2]) > 0.001 and (len(r) < 4 or r[3] in ("—", None))]
            if vib:
                r = vib[0]
                r[2] = r[2] * 1.2
                if len(r) < 4: r.append(f"{m} TIDE+")
                else: r[3] = f"{m} TIDE+"
            else:
                _row(q, "LFO 2", "PITCH", 0.012, f"{m} TIDE+")
                q["lfo"].update({"RATE 2": 0.75, "SHAPE 2": "SINE", "SYNC 2": "FREE"})
        amp["GLIDE"] = max(amp.get("GLIDE", 0.0), 0.1)
        if dly: dly["DUCK"] = max(dly.get("DUCK", 0.0), 0.55)
        if rev: rev["PRE"] = max(rev.get("PRE", 0.0), 0.3); rev["LO CUT"] = max(rev.get("LO CUT", 0.0), 0.45)
    elif kind == "pad":
        if not alive:
            m = _mod(q, "PEAKS", PK(0.18, 0.35, "LFO"))
            if m:
                _row(q, f"{m} PEAKS", "SRC.MORPH" if q["slots"].get("SRC") == "PLAITS" else tone, 0.15)
        _row(q, "RANDOM", tone, 0.06)
        amp["SPREAD"] = max(amp.get("SPREAD", 0.0), 0.8)
        if rev: rev["PRE"] = max(rev.get("PRE", 0.0), 0.28); rev["LO CUT"] = max(rev.get("LO CUT", 0.0), 0.45)
    elif kind == "keys":
        _row(q, "AMP ENV", tone, 0.08)
        _row(q, "RANDOM", tone, 0.04)
        if rev: rev["LO CUT"] = max(rev.get("LO CUT", 0.0), 0.45)
        if dly: dly["DUCK"] = max(dly.get("DUCK", 0.0), 0.5)
    else:
        _row(q, "RANDOM", tone, 0.05)
    return q


# ===================================================================================================== ROUND 5 (22 Dec 2026)
# The 9 signature presets (signature.py) join the bank. Each takes the place of a preset that measured as a near-duplicate of another
# in its category (the distance between their spectra and how they move, rendered on round 4's phrases; work file r5/sim.py), so
# the bank stays at 45 and every sound in it is a different one. KEYS had 23 of 45 and PAD 5, so pads take keys' places. A new preset
# goes at the end of its category; LIVEN then runs on it like any other.
SIGNATURE = {           # out: (in, the preset it was closest to); none of the out-going is one the simulator scripts use
    "FELT KEYS": ("SILK STRINGS", "PIZZICATO"),
    "TOY PIANO": ("TERRAFORM", "MUSIC BOX"),
    "WEST PLUCK": ("INVERSIA", "VIBES"),
    "MBIRA": ("MODAL BLOOM", "FM GLASS"),
    "SYNTH PLUCK": ("CHIP SPARK", "DX BELL"),
    "SWARM": ("SWARM HEAVEN", "STRING MACH"),
    "KOTO": ("TALK GRID", "KS PLUCK"),
    "YOI BASS": ("PHASE BASS", "DX BASS"),
    "GAMELAN": ("PHASE QUAKE", "KALIMBA"),
}


def put_signature(L):
    from signature import signature
    new = {q["name"]: q for q in signature()}
    names = [q["name"] for q in L]
    for out, (inn, _) in SIGNATURE.items():
        if out not in names or inn not in new:
            raise SystemExit(f"bank45_rack: signature swap {out} -> {inn}: not found")
    L = [q for q in L if q["name"] not in SIGNATURE]
    for out, (inn, _) in SIGNATURE.items():
        q = new[inn]
        last = max((i for i, x in enumerate(L) if x["cat"] == q["cat"]), default=len(L) - 1)
        L.insert(last + 1, q)
    return L


# ===================================================================================================== ROUND 6 (22 Dec 2026)
# Every knob earns its place. Each preset's four knobs were rendered across their travel (work file r6/audit.py: a held note or
# chord, each knob at 0, 1/4, 1/2, 3/4 and 1 with the others at rest) and the ones that did too little or swung the loudness were
# fitted; presets_knobfit.json carries the result, as presets_bank45_levels.json carries the loudness fit:
#   "widen": f   the knob's LIN targets (and any target that starts above the knob's rest) reach f times as far; a LIN target
#                that is already under way at the rest position has its base moved back by as much, so the preset sounds the same
#                with its knobs at rest and only the travel either side grows. STEP targets (the glitch at the top) are left alone,
#                and so are targets under way at rest on anything but a module's own parameter (a matrix row, an effect, the envelope
#                or the LFOs: their sum at rest is not a plain one).
#   "add": [[dst, depth, start, end, curve], ...]   (round 7) targets shaped by hand for knobs the two rules above could not fix;
#                start "rest" is the knob's rest position, so they leave the rest sound alone; "ROW main" is the preset's strongest
#                module row (its own connection), its depth taking that row's sign
#   "level": [lo, hi]   dB to add at the knob's 0 and at its top (against the rest position), by AMP.LEVEL targets either side of
#                the rest position, so the knob no longer swings the loudness; the level at rest stays as the loudness fit set it
KNOBFIT = __import__("pathlib").Path(__file__).with_name("presets_knobfit.json")


def _kf_base(q, dst):
    """(get, set) for the value a knob target adds to, or None where the bank does not hold it"""
    if dst.startswith("ROW "):
        n = int(dst[4:])
        if n <= 12:
            if n > len(q["matrix"]): return None
            r = q["matrix"][n - 1]
            return (lambda: r[2], lambda v: r.__setitem__(2, v), (-1.27, 1.27))
        tg = q.get("lfo_tgt") or []
        j = n - 13
        if j >= len(tg) or not tg[j]: return None
        def put(v, j=j):
            tg[j] = (tg[j][0], v)
        return (lambda: tg[j][1], put, (-1.27, 1.27))
    pre, _, par = dst.partition(".")
    box = {"LFO": q.get("lfo"), "AMP": q.get("amp"), "SRC": q["p"].get("SRC"), "SHP": q["p"].get("SHP"), "MOD A": q["p"].get("MODA"),
           "MOD B": q["p"].get("MODB"), "FX 1": q["p"].get("FX1"), "FX 2": q["p"].get("FX2")}.get(pre)
    if box is None or not isinstance(box.get(par), (int, float)): return None
    return (lambda: box[par], lambda v: box.__setitem__(par, v), (0.0, 1.0))


def _touch(q, tr):
    """round 8: how a preset answers playing harder. "vel": the amp's VEL AMT, the level moved so a note at velocity 0.75 (the
    usual playing strength, and the phrases the loudness fit measured) plays as loud as before; "row": [dest, amount] a VELO row
    on the tone, its parameter's base moved back by 0.75 x amount so a note at 0.75 sounds as before"""
    amp = q["amp"]
    if "vel" in tr:
        a, b = amp.get("VEL AMT", 0.0), tr["vel"]
        amp["VEL AMT"] = b
        amp["LEVEL"] = round(min(1.0, amp["LEVEL"] * ((1 - 0.25 * a) / (1 - 0.25 * b)) ** 0.5), 4)   # (gain = LEVEL^2 x (1 - va + va x vel))
    if "db" in tr:                      # the measured trim that brings a note at 0.75 back to the loudness it had
        amp["LEVEL"] = round(min(1.0, amp["LEVEL"] * 10 ** (tr["db"] / 40)), 4)
    if "row" in tr and len(q["matrix"]) < 12:
        dst, amt = tr["row"]
        b = _kf_base(q, dst)
        if b is not None and dst.startswith(("SRC.", "SHP.")):
            get, put, (lo, hi) = b
            nb = get() - 0.75 * amt
            if lo <= nb <= hi:
                put(round(nb, 4))
                q["matrix"].append(["VELO", dst, amt])


def knob_fit(q, fit):
    f = fit.get(q["name"])
    if not f:
        return q
    if "touch" in f:
        _touch(q, f["touch"])
        f = {k: v for k, v in f.items() if k != "touch"}
    q["mtgt"] = [list(t) for t in q["mtgt"]]
    for ks, rule in f.items():
        k = int(ks)
        m = q["macros"][k - 1]
        if "widen" in rule:
            g = rule["widen"]
            for t in q["mtgt"]:
                _, dst, d, s, e, cv = t
                if t[0] != k or cv == "STEP":
                    continue
                nd = max(-1.27, min(1.27, d * g))
                if m <= s:                      # not under way at rest: the rest sound does not move
                    t[2] = round(nd, 3)
                    continue
                if cv != "LIN" or not dst.startswith(("SRC.", "SHP.", "MOD A.", "MOD B.")) or dst.endswith("AMT"):   # (only the modules' own 0..1 parameters, not the bipolar AMTs: a row's depth, the effects' sends and the envelope and LFO times are not plain sums at rest)
                    continue
                b = _kf_base(q, dst)
                if b is None:
                    continue
                get, put, (lo, hi) = b
                nb = get() - (nd - d) * min(1.0, (m - s) / max(e - s, 1e-6))
                if lo <= nb <= hi:
                    put(round(nb, 4))
                    t[2] = round(nd, 3)
        for dst, d, s, e, cv in rule.get("add", []):   # (round 7: targets added by hand; "rest" = the knob's rest position, so nothing moves at rest)
            if dst == "ROW main":       # the preset's own strongest modulator row (a module's, A or B)
                rows = [(abs(r[2]), i) for i, r in enumerate(q["matrix"]) if r[0][:2] in ("A ", "B ")]
                if not rows:
                    continue
                i = max(rows)[1]
                dst, d = f"ROW {i + 1}", d if q["matrix"][i][2] >= 0 else -d
            s = m if s == "rest" else s
            if sum(1 for t in q["mtgt"] if t[0] == k) < 8 and s < e:
                q["mtgt"].append([k, dst, d, round(s, 3), e, cv])
        if "level" in rule:             # after the loudness fit, so q["amp"]["LEVEL"] is the level the preset plays at
            lev = q["amp"]["LEVEL"]
            lo, hi = rule["level"]          # dB at the knob's 0 and its top, against its rest position
            if lo:
                base = min(1.0, lev * 10 ** (lo / 40))       # (LEVEL is a squared gain: 40 log10)
                q["amp"]["LEVEL"] = round(base, 4)
                q["mtgt"].append([k, "AMP.LEVEL", round(lev - base, 3), 0.0, round(m, 3), "LIN"])
            if hi and m < 1:
                q["mtgt"].append([k, "AMP.LEVEL", round(lev * 10 ** (hi / 40) - lev, 3), round(m, 3), 1.0, "LIN"])
    return q
