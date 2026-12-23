"""FM1 Rack update 62 (after FM1 Phase 2 2.42's space-saving pass): changed copies of a few Mutable files (the checkout
itself is never edited). make_units.py writes what files() returns: the .cc copies as units (mi_*.cc) and the headers
under units/, which the build's include path puts ahead of the Mutable checkout. The MIT notice stays at the top of
each copy. Every change leaves every sample the firmware makes exactly as it was:

1. Tables Mutable declares without `const`, so they sit in the FM-1's RAM although nothing writes them: Braids' three
   render-function tables and its waveform table, Peaks' LFO function table and look-up table table, Rings' model
   gains. Declared const (header and definition), they go to flash.
2. Peaks' look-up table table: FM1 Rack runs Peaks' LFO and its envelope (set_adsr: linear, exponential, quartic); only
   the envelope reads through the table, so its other entries point at one of those and the delay-time, gravity and
   filter tables nothing else reads are not linked.
3. Braids' QuestionMark (digital shape 34 = macro shape 47) is past the shape list, which the engine clamps to 46
   (engine/rack.cc list_norm): its function is not compiled and its entry writes silence.
4. (update 67) Rings' sine table: 5,121 floats (a sine and a quarter, for the chorus's cosine), but the only reader FM1
   Rack links is the FM voice (fm_voice.h SineFm: entries 0-4096; the string-synth part with its chorus and ensemble is
   not linked). The first 4,097 are kept: 4 KB less flash, the same numbers.
Unlike Phase 2, FM1 Rack keeps every Braids and Rings model, so nothing else is withdrawn.
"""

HEADERS = {
    "braids/analog_oscillator.h": [("  static RenderFn fn_table_[];", "  static const RenderFn fn_table_[];")],
    "braids/macro_oscillator.h": [("  static RenderFn fn_table_[];", "  static const RenderFn fn_table_[];")],
    "braids/digital_oscillator.h": [("  static RenderFn fn_table_[];", "  static const RenderFn fn_table_[];"),
                                    ("  // void RenderYourAlgo(const uint8_t*, int16_t*, size_t);",
                                     "  void RenderNone(const uint8_t*, int16_t*, size_t);   // (update 62: where QuestionMark was)")],
    "braids/resources.h": [("extern const int16_t* waveform_table[];", "extern const int16_t* const waveform_table[];")],
    "peaks/modulations/lfo.h": [("  static ComputeSampleFn compute_sample_fn_table_[];", "  static const ComputeSampleFn compute_sample_fn_table_[];")],
    "peaks/resources.h": [("extern const uint16_t* lookup_table_table[];", "extern const uint16_t* const lookup_table_table[];")],
    "rings/dsp/part.h": [("  static float model_gains_[RESONATOR_MODEL_LAST];", "  static const float model_gains_[RESONATOR_MODEL_LAST];")],
}
RINGS_STRING_TUNE = [('template<bool enable_dispersion>\nvoid String::ProcessInternal(', "// (round 10, tuning) Rings shortens its loop by the damping filter's delay from a table (lut_svf_shift) and assumes the\n// dispersion allpass delays the fundamental by its own length. Neither is exact: the stiffer and brighter the string, the\n// further off its pitch (measured: +7 to +78 cents sharp, or 20 to 30 flat, by preset and note). This works out both\n// delays at the fundamental once a block (the SVF's exact phase, the allpass's exact phase at its whole-sample length) and\n// sets the loop so its total delay is one period. Below 11.7 Hz (src_ratio < 1) the original table is used.\nstatic inline float rack_string_tune(float n0, float damping_f, float dispersion, bool disp) {\n  const float w = 6.2831853f / n0;\n  const float W = tanf(0.5f * w) / stmlib::OnePole::tan<stmlib::FREQUENCY_ACCURATE>(damping_f);   // the SVF's own coefficient\n  const float t_svf = atan2f(2.0f * W, 1.0f - W * W) / w;\n  float k = (n0 - t_svf) / n0;\n  if (disp && dispersion > 0.0f) {\n    const float stretch = dispersion * (2.0f - dispersion) * 0.475f;\n    const float g = -0.618f * dispersion / (0.15f + fabsf(dispersion));\n    for (int it = 0; it < 2; ++it) {\n      const float dl = n0 * k - 1.0f, ap = dl * stretch, mn = dl - ap;\n      if (!(ap >= 4.0f && mn >= 4.0f)) break;\n      const float d = floorf(ap), th = w * d;\n      const float t_ap = d + 2.0f * atan2f(g * sinf(th), 1.0f - g * cosf(th)) / w;\n      k = (n0 - t_svf - (t_ap - ap)) / n0;\n    }\n  }\n  return k;\n}\n\ntemplate<bool enable_dispersion>\nvoid String::ProcessInternal("),
                     ('  ParameterInterpolator damping_compensation_modulation(\n      &previous_damping_compensation_,\n      1.0f - Interpolate(lut_svf_shift, damping_cutoff, 1.0f),\n      size);', '  ParameterInterpolator damping_compensation_modulation(\n      &previous_damping_compensation_,\n      src_ratio >= 1.0f ? rack_string_tune(delay, damping_f, dispersion_, enable_dispersion)   // round 10: exact\n                        : 1.0f - Interpolate(lut_svf_shift, damping_cutoff, 1.0f),\n      size);')]
PLAITS_STRING_TUNE = [('template<StringNonLinearity non_linearity>\nvoid String::ProcessInternal(', "// (round 10, tuning) Plaits' string sets its loop from a table for the damping filter's delay (lut_svf_shift) and an\n// empirical allowance for the stiffness allpass whose correction stops at 2.1 (from about 76 Hz down), and leaves out the\n// DC blocker's small phase lead. Low notes came out up to 90 cents sharp, middle ones a few cents off. This works out the\n// three delays at the fundamental once a block (the SVF's exact phase from its own coefficient, the allpass's exact phase\n// at its whole-sample length, the DC blocker's lead) and sets the loop to one period. Below 11.7 Hz the original is used.\nstatic inline float rack_pstring_extra(float w, float damping_f, float ap, float g, bool use_ap) {\n  // the delays besides the main line, in samples, at angular frequency w: the SVF's phase, the DC blocker's lead, the allpass\n  const float W = tanf(0.5f * w) / stmlib::OnePole::tan<stmlib::FREQUENCY_FAST>(damping_f);\n  const float r = 1.0f - 20.0f / kSampleRate;\n  float e = atan2f(2.0f * W, 1.0f - W * W) / w - ((3.14159265f - w) * 0.5f - atan2f(r * sinf(w), 1.0f - r * cosf(w))) / w;\n  if (use_ap) {\n    const float a = floorf(ap), th = w * a;\n    e += a + 2.0f * atan2f(g * sinf(th), 1.0f - g * cosf(th)) / w;\n  }\n  return e;\n}\nstatic inline float rack_pstring_tune(float n0, float damping_f, float sp, float c, float g, bool disp) {\n  // the loop length that puts the fundamental, then the octave partial, close to their pitches (the extra delay at each,\n  // weighted 0.7 and 0.3): in this model the upper partials run flat of the fundamental, and a plucked string's octave is often its loudest\n  const float w = 6.2831853f / n0;\n  float d = n0;\n  for (int it = 0; it < 4; ++it) {\n    const float ap = d * sp, mn = d - ap * c;\n    const bool use_ap = disp && sp > 0.0f && ap >= 4.0f && mn >= 4.0f;\n    const float e1 = rack_pstring_extra(w, damping_f, ap, g, use_ap), e2 = rack_pstring_extra(2.0f * w, damping_f, ap, g, use_ap);\n    d = n0 - (0.7f * e1 + 0.3f * e2) + (use_ap ? ap * c : 0.0f);\n  }\n  return d;\n}\n\ntemplate<StringNonLinearity non_linearity>\nvoid String::ProcessInternal("),
                      ('  float damping_compensation = Interpolate(lut_svf_shift, damping_cutoff, 1.0f);\n  \n  // Linearly interpolate delay time.\n  ParameterInterpolator delay_modulation(\n      &delay_, delay * damping_compensation, size);\n  \n  float stretch_point = non_linearity_amount * (2.0f - non_linearity_amount) * 0.225f;\n  float stretch_correction = (160.0f / kSampleRate) * delay;\n  CONSTRAIN(stretch_correction, 1.0f, 2.1f);\n', '  float damping_compensation = Interpolate(lut_svf_shift, damping_cutoff, 1.0f);\n  \n  float stretch_point = non_linearity_amount * (2.0f - non_linearity_amount) * 0.225f;\n  float stretch_correction = (160.0f / kSampleRate) * delay;\n  CONSTRAIN(stretch_correction, 1.0f, 2.1f);\n  \n  // Linearly interpolate delay time. (round 10: the exact loop length, rack_pstring_tune)\n  ParameterInterpolator delay_modulation(\n      &delay_, src_ratio >= 1.0f\n          ? rack_pstring_tune(delay, damping_f, stretch_point, (0.408f - stretch_point * 0.308f) * stretch_correction,\n                              -0.618f * non_linearity_amount / (0.15f + fabsf(non_linearity_amount)),\n                              non_linearity == STRING_NON_LINEARITY_DISPERSION)\n          : delay * damping_compensation, size);\n')]
SOURCES = {
    "plaits/dsp/physical_modelling/string.cc": PLAITS_STRING_TUNE,   # round 10: Plaits strings in tune
    "rings/dsp/string.cc": RINGS_STRING_TUNE,   # round 10: Rings strings in tune
    "braids/analog_oscillator.cc": [("\nAnalogOscillator::RenderFn AnalogOscillator::fn_table_[] = {", "\nconst AnalogOscillator::RenderFn AnalogOscillator::fn_table_[] = {")],
    "braids/macro_oscillator.cc": [("\nMacroOscillator::RenderFn MacroOscillator::fn_table_[] = {", "\nconst MacroOscillator::RenderFn MacroOscillator::fn_table_[] = {")],
    "braids/resources.cc": [("\nconst int16_t* waveform_table[] = {", "\nconst int16_t* const waveform_table[] = {")],
    "peaks/modulations/lfo.cc": [("\nLfo::ComputeSampleFn Lfo::compute_sample_fn_table_[] = {", "\nconst Lfo::ComputeSampleFn Lfo::compute_sample_fn_table_[] = {")],
    "peaks/resources.cc": [("\nconst uint16_t* lookup_table_table[] = {", "\nconst uint16_t* const lookup_table_table[] = {"),
                           ("  lut_delay_times,\n  lut_gravity,\n  lut_env_linear,\n  lut_env_expo,\n  lut_env_quartic,\n  lut_raised_cosine,\n  lut_svf_cutoff,\n  lut_svf_damp,\n  lut_svf_scale,\n};",
                            "  lut_env_linear,\n  lut_env_linear,\n  lut_env_linear,\n  lut_env_expo,\n  lut_env_quartic,\n  lut_env_linear,\n  lut_env_linear,\n  lut_env_linear,\n  lut_env_linear,\n};")],
}
RINGS_PART = [("\nfloat Part::model_gains_[] = {", "\nconst float Part::model_gains_[] = {")]
NOTE = "// Generated by make_units.py (make_mutable_slim.py, FM1 Rack update 62) from pichenettes/eurorack's %s (MIT): %s. The MIT notice below is the original's.\n"


def _sub(text, old, new, what):
    assert text.count(old) == 1, "make_mutable_slim: %s changed: %s" % (what, old[:60])
    return text.replace(old, new)


def apply_list(text, edits, what):
    for old, new in edits:
        text = _sub(text, old, new, what)
    return text


def _digital(c):
    lines = c.split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("void DigitalOscillator::RenderQuestionMark("))
    j = i
    while lines[j] != "}":
        j += 1
    lines[i:j + 1] = ["#if 0   // (update 62: never reached)"] + lines[i:j + 1] + ["#endif"]
    c = "\n".join(lines)
    if c.count("  &DigitalOscillator::RenderQuestionMark,\n"):
        c = _sub(c, "  &DigitalOscillator::RenderQuestionMark,\n", "  &DigitalOscillator::RenderNone,\n", "digital table")
    else:
        c = _sub(c, "  &DigitalOscillator::RenderQuestionMark\n};", "  &DigitalOscillator::RenderNone\n};", "digital table")
    c = _sub(c, "\n/* static */\nDigitalOscillator::RenderFn DigitalOscillator::fn_table_[] = {",
             "\nvoid DigitalOscillator::RenderNone(const uint8_t*, int16_t* buffer, size_t size) {\n  while (size--) *buffer++ = 0;\n}\n\n/* static */\nconst DigitalOscillator::RenderFn DigitalOscillator::fn_table_[] = {",
             "digital table")
    return c


def _rings_sine(c):
    a = c.index("\nconst float lut_sine[] = {")
    b = c.index("};", a)
    nums = c[c.index("{", a) + 1:b].split(",")
    nums = [n.strip() for n in nums if n.strip()]
    if len(nums) != 5121:
        raise SystemExit("make_mutable_slim: Rings' lut_sine is not the 5,121 floats expected")
    keep = nums[:4097]
    body = "".join(("\n  " if i % 4 == 0 else " ") + v + "," for i, v in enumerate(keep))
    return c[:a] + "\nconst float lut_sine[] = {   // (update 67: the first 4,097 of 5,121: what SineFm reads)" + body + "\n" + c[b:]


def files(eur):
    """{path under units/: text}: the headers (braids/..., ...) and the sources as mi_*.cc names."""
    out = {}
    for rel, edits in HEADERS.items():
        out[rel] = (NOTE % (rel, "const tables")) + apply_list((eur / rel).read_text(), edits, rel)
    for rel, edits in SOURCES.items():
        out["mi_" + rel.replace("/", "_")] = (NOTE % (rel, "const tables")) + apply_list((eur / rel).read_text(), edits, rel)
    out["mi_rings_resources.cc"] = (NOTE % ("rings/resources.cc", "lut_sine cut to what FM1 Rack reads")) + _rings_sine((eur / "rings/resources.cc").read_text())
    out["mi_braids_digital_oscillator.cc"] = (NOTE % ("braids/digital_oscillator.cc", "const table, QuestionMark left out")) + _digital((eur / "braids/digital_oscillator.cc").read_text())
    return out
