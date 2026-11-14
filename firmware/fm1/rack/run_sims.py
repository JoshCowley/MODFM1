#!/usr/bin/env python3
"""Run every check of the FM1 Rack firmware that runs on a computer, and say PASS or FAIL for each.

  python3 run_sims.py                 build what is missing or out of date, then run everything
  python3 run_sims.py sim_save sim_u38   only those scripts (the sound-side check still runs; --no-host skips it)
  python3 run_sims.py --no-build      do not build (use what is in build/)
  python3 run_sims.py --node-tests    also run ../../tests/run_tests.mjs (needs node and firmware/desktop/build.sh run first)

It runs:
  1. rack_host, the sound side on its own (build_host.sh, then build/host/rack_host): must end "all passed".
  2. each sim_*.txt through fm1-base's host simulator (build/host/fm1rack_host SCRIPT OUTDIR).
  3. with --node-tests, run_tests.mjs.

A script fails if the simulator exits non-zero or crashes (a signal), prints a FAIL line (a failed `expect`,
`expect_out`, `expect_no_out`, `said` or `unsaid`), prints a sanitiser report, if fewer of its checks printed "ok"
than the script has, or if a screenshot or recording it names (`shot`, `wav`, `fbdump`) is missing or empty.
Exit status: 0 when everything passed, 1 otherwise.

Where things are (set these if yours are somewhere else):
  FM1_BASE   fm1-base's folder (default: ../fm1-base next to this repository)
  EURORACK   pichenettes/eurorack (default: ../eurorack next to this repository, as fm1.toml says)
The `said` / `unsaid` lines read the screen-reader log, which the simulator writes only when FM1B_SAID_LOG
is set; this runner sets it for every script (build/sims/NAME/said.log). Run by hand, set it yourself.
"""
import argparse, concurrent.futures as cf, os, re, shutil, subprocess, sys, time

RACK = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(RACK, "..", "..", ".."))
FM1_BASE = os.path.abspath(os.environ.get("FM1_BASE", os.path.join(REPO, "..", "fm1-base")))
HOST_BIN = os.path.join(RACK, "build", "host", "fm1rack_host")
RACK_HOST = os.path.join(RACK, "build", "host", "rack_host")
SIMS = os.path.join(RACK, "build", "sims")
CHECK_CMDS = ("expect", "expect_out", "expect_no_out", "expect_sysex", "said", "unsaid")
SANITISER = re.compile(r"(AddressSanitizer|UndefinedBehaviorSanitizer|LeakSanitizer|ThreadSanitizer|runtime error:|"
                       r"SUMMARY: \w*Sanitizer|Segmentation fault|stack smashing)")


def newest(paths):
    t = 0.0
    for p in paths:
        for d, _, fs in os.walk(p) if os.path.isdir(p) else [(os.path.dirname(p), 0, [os.path.basename(p)])]:
            if os.sep + "build" in d or os.sep + "units" in d:
                continue
            for f in fs:
                if f.endswith((".c", ".cc", ".h", ".py", ".toml", ".txt", ".sh")) and not f.startswith("sim_"):
                    t = max(t, os.path.getmtime(os.path.join(d, f)))
    return t


def stale(binary, inputs):
    return not os.path.exists(binary) or os.path.getmtime(binary) < newest(inputs)


def run(cmd, **kw):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", **kw)


def build(args):
    ok = True
    if args.rebuild or stale(RACK_HOST, [RACK, os.path.join(REPO, "engine")]):
        print("building rack_host (build_host.sh) ...", flush=True)
        r = run(["sh", os.path.join(RACK, "build_host.sh")])
        if r.returncode:
            print(r.stdout[-3000:])
            print("BUILD FAILED: build_host.sh (is EURORACK set? default: ../eurorack next to the repository)")
            ok = False
    if ok and (args.rebuild or stale(HOST_BIN, [RACK, os.path.join(REPO, "engine"), os.path.join(FM1_BASE, "host"),
                                                  os.path.join(FM1_BASE, "lib"), os.path.join(FM1_BASE, "device")])):
        print("building the host simulator (fm1-base tools/build.py --host) ...", flush=True)
        r = run([sys.executable, os.path.join(FM1_BASE, "tools", "build.py"), RACK, "--host"])
        if r.returncode or not os.path.exists(HOST_BIN):
            print(r.stdout[-3000:])
            print("BUILD FAILED: tools/build.py --host (is FM1_BASE set? default: ../fm1-base next to the repository)")
            ok = False
    return ok


def check_rack_host():
    r = run([RACK_HOST], cwd=RACK)
    last = r.stdout.strip().split("\n")[-1] if r.stdout.strip() else ""
    ok = r.returncode == 0 and last == "all passed" and "FAIL" not in r.stdout and not SANITISER.search(r.stdout)
    return ok, ("all passed" if ok else "rc=%d, last line: %s" % (r.returncode, last[:80]))


def script_info(path):
    """the checks the script holds, and the files it says it writes"""
    n, files = 0, []
    for line in open(path, errors="replace"):
        w = line.split()
        if not w or w[0].startswith("#"):
            continue
        if w[0] in CHECK_CMDS:
            n += 1
        elif w[0] in ("shot", "wav", "fbdump") and len(w) > 1:
            files.append((w[0], w[1]))
    return n, files


def file_problem(kind, path):
    if not os.path.exists(path):
        return "missing"
    size = os.path.getsize(path)
    if size == 0:
        return "empty"
    head = open(path, "rb").read(12)
    if kind == "shot" and head[:4] != b"\x89PNG":
        return "not a PNG"
    if kind == "wav" and (head[:4] != b"RIFF" or size <= 44):
        return "no samples"
    return None


def run_script(name, timeout):
    script = os.path.join(RACK, name + ".txt")
    out = os.path.join(SIMS, name)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    n_checks, files = script_info(script)
    env = dict(os.environ, FM1B_SAID_LOG=os.path.join(out, "said.log"))
    why = []
    try:
        r = subprocess.run([HOST_BIN, script, out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                           errors="replace", timeout=timeout, env=env, cwd=out)
        text, rc = r.stdout, r.returncode
    except subprocess.TimeoutExpired as e:
        text, rc = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or ""), None
        why.append("timeout %ds" % timeout)
    open(os.path.join(out, "run.log"), "w").write(text)
    if rc is not None and rc < 0:
        why.append("crash (signal %d)" % -rc)
    elif rc:
        why.append("exit %d" % rc)
    fails = [l for l in text.split("\n") if l.startswith("FAIL")]
    if fails:
        why.append("%d failed check%s (first: %s)" % (len(fails), "s" if len(fails) > 1 else "", fails[0][:70]))
    if "EXPECTATIONS FAILED" in text and not fails:
        why.append("EXPECTATIONS FAILED")
    if SANITISER.search(text):
        why.append("sanitiser report")
    n_ok = len([l for l in text.split("\n") if l.startswith("  ok ")])
    if n_ok < n_checks and not fails:
        why.append("only %d of %d checks ran" % (n_ok, n_checks))
    bad = [(f, file_problem(k, os.path.join(out, f))) for k, f in files]
    bad = [b for b in bad if b[1]]
    if bad:
        why.append("%d output file%s %s (first: %s)" % (len(bad), "s" if len(bad) > 1 else "", bad[0][1], bad[0][0]))
    if not os.path.exists(os.path.join(out, "midi_out.txt")):
        why.append("no midi_out.txt")
    return name, not why, n_ok, n_checks, len(files), "; ".join(why)


def node_tests():
    node = shutil.which("node")
    if not node:
        return None, "skipped: node not found"
    if not os.path.exists(os.path.join(REPO, "firmware", "desktop", "build", "rack_cli")):
        return None, "skipped: run firmware/desktop/build.sh first"
    r = run([node, os.path.join(REPO, "firmware", "tests", "run_tests.mjs")], cwd=REPO)
    steps = [l for l in r.stdout.split("\n") if l.startswith(("PASS", "FAIL"))]
    return r.returncode == 0, "%d steps, %d FAIL" % (len(steps), len([s for s in steps if s.startswith("FAIL")]))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("scripts", nargs="*", help="script names (sim_save or sim_save.txt); default: all sim_*.txt")
    ap.add_argument("--no-build", action="store_true", help="do not build")
    ap.add_argument("--rebuild", action="store_true", help="build both, even if they look up to date")
    ap.add_argument("--no-host", action="store_true", help="skip rack_host")
    ap.add_argument("--node-tests", action="store_true", help="also run firmware/tests/run_tests.mjs")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=600, help="seconds a script may run")
    args = ap.parse_args()

    names = sorted(f[:-4] for f in os.listdir(RACK) if re.fullmatch(r"sim_.*\.txt", f) and f != "sim_results.txt")
    if args.scripts:
        want = [s[:-4] if s.endswith(".txt") else s for s in args.scripts]
        missing = [w for w in want if w not in names]
        if missing:
            print("no such script:", ", ".join(missing))
            return 2
        names = [n for n in names if n in want]
    if not args.no_build and not build(args):
        return 1
    for b in (HOST_BIN,) + (() if args.no_host else (RACK_HOST,)):
        if not os.path.exists(b):
            print("missing %s (run without --no-build)" % os.path.relpath(b, RACK))
            return 1

    rows = []                                       # (label, passed, detail)
    if not args.no_host:
        ok, d = check_rack_host()
        rows.append(("rack_host", ok, d))
    with cf.ThreadPoolExecutor(args.jobs) as ex:
        results = list(ex.map(lambda n: run_script(n, args.timeout), names))
    for name, ok, n_ok, n_checks, n_files, why in results:
        rows.append((name, ok, "%d/%d checks, %d files%s" % (n_ok, n_checks, n_files, "  " + why if why else "")))
    if args.node_tests:
        ok, d = node_tests()
        rows.append(("run_tests.mjs", bool(ok), d) if ok is not None else ("run_tests.mjs", False, d))

    w = max(len(r[0]) for r in rows)
    for label, ok, d in rows:
        print("%-*s  %s  %s" % (w, label, "PASS" if ok else "FAIL", d))
    n_pass = len([r for r in rows if r[1]])
    n_sim = len(results)
    sim_pass = len([r for r in results if r[1]])
    total_checks = sum(r[3] for r in results)
    print("-" * 60)
    print("%s: %d of %d scripts PASS (%d checks in them), %d of %d rows PASS%s" % (
        "ALL PASSED" if n_pass == len(rows) else "FAILED", sim_pass, n_sim, total_checks, n_pass, len(rows),
        "" if args.node_tests else "; run_tests.mjs not run (--node-tests)"))
    return 0 if n_pass == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
