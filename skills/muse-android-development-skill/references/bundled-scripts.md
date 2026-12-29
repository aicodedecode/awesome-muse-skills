# Bundled scripts (docs-only submission)

This catalog accepts markdown only, so the two helper scripts are embedded below verbatim. Before first use, Muse must recreate them exactly at `scripts/ux_check.py` and `scripts/gate.py` in the installed skill folder (via its write tool), then run them as SKILL.md directs. Do not paraphrase or shorten them.


## scripts/ux_check.py

```python
#!/usr/bin/env python3
"""ux_check.py — HARDCORE Android UX gate (android-app-builder + UX report).

Usage:
  python3 ux_check.py [project_root] [--json] [--lenient] [--min-score 90]
                      [--with-gate]
  python3 ux_check.py checklist
  python3 ux_check.py gate <args...>     # tool-call: delegate to gate.py

STRICT IS THE DEFAULT: warnings fail the gate and score must be >= 90
(--min-score). --lenient restores warn-only behaviour (never use it to ship).
--strict is accepted for compatibility and is already the default.

Hardcore rules (static, no build):
  tokens      hardcoded Color(0x..), .dp/.sp literals outside Theme/Token/
              Type/Shape/Spacing files, padding not on the 4dp grid,
              no spacing-token object, no Typography scale, fontSize=/sp
              literals, hardcoded fontWeight in screens
  touch       clickable/IconButton/Button under 48dp, size(N.dp) N<48 on an
              interactive element, no 48dp minimum declared anywhere
  states      Loading/Empty/Error/Offline/PermissionDenied missing, no
              sealed UiState+StateFlow, no retry action on Error, no
              loading indicator, collectAsState (not lifecycle)
  animation   no enter/exit or content animation, infinite animation with
              no reduced-motion/animation-off guard
  a11y        Icon/Image contentDescription null/missing/hardcoded,
              clickable without role/semantics, semantics missing entirely
  i18n/icon   hardcoded Text(".."), emoji/symbol as icon, TODO/lorem/
              placeholder copy, hardcoded route strings navigate("..")
  navigation  no NavHost/type-safe routes (unless SPEC says single-screen),
              no back handling, navigate() with raw string route
  errors      empty catch, catch(Exception) without CancellationException
              rethrow, printStackTrace/Log.d in main, hardcoded http URL
  structure   @Composable screen file without @Preview, no unit tests,
              ViewModel/Repository/UseCase without a test file, LazyColumn/
              LazyRow items() without key=, composable >150 lines,
              mutableStateOf without remember, LaunchedEffect(Unit) data load
  kotlin      !!, GlobalScope, double-tap: Button without enabled= guard
              while a Loading state exists
Exit 0 = pass, 1 = fail, 2 = usage/no project.
"""
import json, pathlib, re, subprocess, sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
CHECKS = []

def add(level, rule, file, line, msg):
    CHECKS.append({"level": level, "rule": rule, "file": str(file),
                   "line": line, "msg": msg})

TOKEN_FILE = re.compile(r"(Theme|Color|Token|Type|Shape|Spacing|Dimen|DesignSystem)")

def scan(root: pathlib.Path):
    def rel(p): return p.relative_to(root) if p.is_relative_to(root) else p
    all_kt = [p for p in root.rglob("*.kt") if "build" not in rel(p).parts]
    kt = [p for p in all_kt if "src/test" not in str(rel(p))
          and "src/androidTest" not in str(rel(p))]
    tests = [p for p in all_kt if "src/test" in str(rel(p))
             or "src/androidTest" in str(rel(p))]
    if not kt:
        add("fail", "project", root, 0, "no .kt files — run from Android project root")
        return
    all_text, per_file = "", {}
    for p in kt:
        t = p.read_text(errors="replace"); per_file[p] = t; all_text += "\n" + t
    spec_text = ""
    spec = root / "SPEC.md"
    if spec.exists(): spec_text = spec.read_text(errors="replace")

    for p, text in per_file.items():
        r, lines = rel(p), text.splitlines()
        is_token = bool(TOKEN_FILE.search(p.name))
        is_screen = bool(re.search(r"@Composable", text)) and not is_token
        # --- per-line rules ---
        for i, line in enumerate(lines, 1):
            ctx = "\n".join(lines[max(0, i - 3):i + 2])
            if not is_token and re.search(r"Color\(0x[0-9A-Fa-f]{6,8}\)", line):
                add("fail", "token-color", r, i, "hardcoded Color(0x..) — theme token only")
            if not is_token:
                for m in re.finditer(r"(?<![\w.])(\d+(?:\.\d+)?)\.(dp|sp)\b", line):
                    v, unit = float(m.group(1)), m.group(2)
                    if v == 0: continue
                    add("fail", f"hardcoded-{unit}", r, i,
                        f"hardcoded {m.group(0)} outside token file — use Spacing/Typography token")
                    if unit == "dp" and "padding" in line and v % 4 != 0:
                        add("fail", "spacing-grid", r, i,
                            f"padding {v}dp off the 4dp grid")
            if re.search(r"fontSize\s*=", line) and not is_token:
                add("fail", "typography", r, i, "fontSize= in screen — MaterialTheme.typography scale only")
            if re.search(r"fontWeight\s*=\s*FontWeight\.", line) and not is_token:
                add("warn", "typography", r, i, "hardcoded FontWeight — typography token")
            # touch targets
            m = re.search(r"\.(?:size|height|width)\((\d+(?:\.\d+)?)\.dp\)", line)
            if m and float(m.group(1)) < 48 and re.search(
                    r"clickable|IconButton|Button|onClick", ctx):
                add("fail", "touch-target", r, i,
                    f"interactive element {m.group(1)}dp < 48dp minimum")
            if re.search(r'contentDescription\s*=\s*null', line) and re.search(r"Icon\(|Image\(", ctx):
                add("fail", "a11y", r, i, "Icon/Image contentDescription=null — label or decorative+semantics")
            if re.search(r'contentDescription\s*=\s*"', line):
                add("fail", "a11y-i18n", r, i, "hardcoded contentDescription — stringResource")
            if re.search(r'Text\(\s*"[A-Za-z]', line):
                add("fail", "i18n", r, i, "hardcoded Text string — stringResource")
            if re.search(r'Text\(\s*"[\U0001F300-\U0001FAFF☀-➿]', line):
                add("fail", "emoji-icon", r, i, "emoji/symbol as icon — real icon only")
            if "!!" in line or "GlobalScope" in line:
                add("fail", "kotlin", r, i, "!! / GlobalScope banned")
            if re.search(r"\bTODO\(|Lorem ipsum|placeholder text", line, re.I):
                add("fail", "placeholder", r, i, "TODO/lorem/placeholder shipped in UI code")
            if re.search(r'navigate\(\s*"', line):
                add("fail", "navigation", r, i, 'navigate("raw-string") — type-safe route object')
            if re.search(r"catch\s*\([^)]*\)\s*\{\s*\}", line) or \
               re.search(r"catch\s*\([^)]*\)\s*$", line) and i < len(lines) and lines[i].strip() == "}":
                add("fail", "error-handling", r, i, "empty catch — error swallowed silently")
            if "printStackTrace" in line or re.search(r"Log\.[dv]\(", line):
                add("fail", "error-handling", r, i, "printStackTrace/Log.d in main — real error state + logger")
            if re.search(r'"http://', line):
                add("fail", "error-handling", r, i, "hardcoded http:// URL — https + config")
            if "mutableStateOf" in line and "remember" not in ctx and "ViewModel" not in text:
                add("warn", "state-hoisting", r, i, "mutableStateOf without remember — state lost on recomposition")
            if re.search(r"LaunchedEffect\(Unit\)", line):
                add("warn", "state-hoisting", r, i, "LaunchedEffect(Unit) — key it or load in ViewModel")
            if re.search(r"\.clickable\s*(\{|\(onClick)", line) and "role" not in ctx and "semantics" not in ctx:
                add("warn", "a11y", r, i, "clickable without role/semantics — screen reader cannot tell what it is")
        # --- per-file rules ---
        if is_screen and re.search(r"fun\s+\w*(Screen|Page|Route)\b", text) \
                and "@Preview" not in text:
            add("fail", "preview", r, 0, "screen composable without @Preview — preview every screen/state")
        if re.search(r"Lazy(Column|Row|VerticalGrid|HorizontalGrid)", text) \
                and re.search(r"\bitems\(", text) and "key" not in text:
            add("fail", "list-key", r, 0, "lazy items() without key= — unstable identity, wrong animations/state")
        # long composables
        for m in re.finditer(r"@Composable\s*\n(?:private\s+|internal\s+)?fun\s+(\w+)", text):
            start = text[:m.start()].count("\n") + 1
            nxt = text.find("\n@Composable", m.end())
            end = text[:nxt].count("\n") if nxt > 0 else len(lines)
            if end - start > 150:
                add("warn", "structure", r, start,
                    f"composable {m.group(1)} is {end-start} lines >150 — split it")
        if re.search(r"catch\s*\(\s*\w+\s*:\s*Exception\s*\)", text) \
                and "CancellationException" not in text:
            add("fail", "error-handling", r, 0,
                "catch(Exception) without CancellationException rethrow — breaks structured concurrency")

    # --- project-wide rules ---
    for state in ("Loading", "Empty", "Error", "Offline", "PermissionDenied"):
        if state not in all_text:
            lvl = "fail" if state in ("Loading", "Empty", "Error") else "warn"
            add(lvl, "state", "-", 0, f"no '{state}' state — design it, don't discover it on the phone")
    if "UiState" not in all_text or "StateFlow" not in all_text:
        add("fail", "state", "-", 0, "no sealed UiState + StateFlow — one state model per screen")
    if "collectAsStateWithLifecycle" not in all_text:
        add("fail", "kotlin", "-", 0, "collectAsStateWithLifecycle not used — lifecycle-safe collection required")
    if not re.search(r"CircularProgressIndicator|LinearProgressIndicator|Shimmer|skeleton", all_text, re.I):
        add("fail", "state", "-", 0, "no loading indicator (progress/shimmer) for Loading state")
    if "Error" in all_text and not re.search(r"retry|onRetry|Retry", all_text):
        add("fail", "error-handling", "-", 0, "Error state without retry action — dead end for the user")
    if re.search(r"\bButton\(", all_text) and "Loading" in all_text \
            and not re.search(r"enabled\s*=", all_text):
        add("warn", "double-tap", "-", 0, "Button has no enabled= guard while Loading exists — double-tap duplicates")
    # design system / tokens / typography / spacing
    if not re.search(r"MaterialTheme|dynamicDarkColorScheme|dynamicLightColorScheme|darkColorScheme|lightColorScheme", all_text):
        add("fail", "design-system", "-", 0, "no MaterialTheme/colorScheme — lock one design system first")
    if not re.search(r"object\s+(Spacing|Tokens|Dimens|AppSpacing)\b", all_text):
        add("fail", "spacing-token", "-", 0, "no Spacing/Tokens object — spacing must come from tokens")
    if not re.search(r"\bTypography\s*\(", all_text):
        add("fail", "typography", "-", 0, "no Typography() scale defined — type scale is part of the design system")
    if not re.search(r"48\.dp|minimumInteractiveComponentSize|touchTarget|TouchTarget", all_text):
        add("warn", "touch-target", "-", 0, "no 48dp touch-target token/minimum declared anywhere")
    # animation + reduced motion
    if not re.search(r"AnimatedVisibility|AnimatedContent|Crossfade|animate\w+AsState|NavHost.*enterTransition|tween\(|spring\(", all_text):
        add("fail", "animation", "-", 0, "no animation (AnimatedVisibility/Crossfade/animate*AsState) — feedback is UX")
    if re.search(r"rememberInfiniteTransition|infiniteRepeatable", all_text) \
            and not re.search(r"reducedMotion|animationEnabled|animationsEnabled|disableAnimations", all_text, re.I):
        add("fail", "animation", "-", 0, "infinite animation without reduced-motion/animation-off guard")
    # accessibility presence
    if re.search(r"\bIcon\(|\bImage\(", all_text) and "contentDescription" not in all_text:
        add("fail", "a11y", "-", 0, "Icon/Image used but no contentDescription anywhere")
    if "semantics" not in all_text:
        add("warn", "a11y", "-", 0, "no semantics{} anywhere — check screen-reader experience")
    # navigation
    single = bool(re.search(r"single[- ]screen", spec_text, re.I))
    if not single and not re.search(r"NavHost|NavController|rememberNavController", all_text):
        add("fail", "navigation", "-", 0, "no NavHost/NavController (or SPEC 'single-screen') — navigation must be designed")
    if re.search(r"NavHost", all_text) and not re.search(r"sealed\s+(interface|class)\s+\w*(Route|Destination)|@Serializable.*\n.*(object|data class)\s+\w+", all_text):
        add("warn", "navigation", "-", 0, "NavHost without type-safe sealed routes")
    if not single and not re.search(r"BackHandler|popBackStack|navigateUp|onBack", all_text):
        add("warn", "navigation", "-", 0, "no back handling (BackHandler/popBackStack/onBack)")
    # tests / preview coverage
    test_text = "\n".join(p.read_text(errors="replace") for p in tests)
    if not tests or "@Test" not in test_text:
        add("fail", "test", "-", 0, "no unit tests (@Test) — test-first is the gate, not a suggestion")
    for p, text in per_file.items():
        if re.search(r"(ViewModel|Repository|UseCase)\b", p.name) and tests \
                and p.stem not in test_text:
            add("warn", "test", rel(p), 0, f"{p.stem} has no matching test referencing it")
    # SPEC promise
    if not spec.exists():
        add("fail", "spec", "SPEC.md", 0, "SPEC.md missing — one-line promise + will-not-do list required")
    else:
        s = spec_text.lower()
        if not any(k in s for k in ("will not", "out of scope", "korbe na", "non-goal")):
            add("fail", "spec", "SPEC.md", 0, "SPEC.md lacks will-not-do / out-of-scope list")
        if not any(k in s for k in ("promise", "one job", "main job")):
            add("warn", "spec", "SPEC.md", 0, "SPEC.md lacks one-line promise / main job")

CHECKLIST = """Follow checklist (UX report 2026-12-30, HARDCORE):
[ ] One design system: color + Typography() scale + Spacing tokens, zero hardcoded dp/sp/Color in screens
[ ] One clear job, one-line promise + will-not-do list in SPEC.md
[ ] Every screen: Loading/Empty/Error(+retry)/Offline/PermissionDenied, sealed UiState+StateFlow
[ ] Touch targets >=48dp, real icons, contentDescription=stringResource, semantics/role, contrast 4.5:1
[ ] Animation on state/content change + reduced-motion guard; progress/shimmer, undo where destructive
[ ] Type-safe navigation + back handling (or SPEC single-screen); main job in 1-2 taps
[ ] No empty catch, CancellationException rethrown, no Log.d/printStackTrace, https only
[ ] @Preview per screen, lazy items key=, unit tests for ViewModel/Repository/UseCase
[ ] ux_check.py STRICT pass (score>=90, warnings=fail) + gate.py check pass before done
[ ] Same signing, emulator/screenshot seen before phone test, honest changelog"""

def score_of(fails, warns):
    """100 minus deductions, capped per rule so one repeated sin can't go negative."""
    per_rule = {}
    for c in fails: per_rule[c["rule"]] = per_rule.get(c["rule"], 0) + 10
    for c in warns: per_rule[c["rule"]] = per_rule.get(c["rule"], 0) + 3
    return max(0, 100 - sum(min(v, 25) for v in per_rule.values()))

def main(argv):
    if argv and argv[0] == "checklist":
        print(CHECKLIST); return 0
    if argv and argv[0] == "gate":
        return subprocess.run([sys.executable, str(SKILL_DIR/"scripts"/"gate.py"), *argv[1:]]).returncode
    strict = "--lenient" not in argv          # strict by default
    as_json = "--json" in argv; with_gate = "--with-gate" in argv
    min_score = 90
    args, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--min-score" and i + 1 < len(argv):
            min_score = int(argv[i + 1]); i += 2; continue
        if a.startswith("--min-score="):
            min_score = int(a.split("=", 1)[1]); i += 1; continue
        if not a.startswith("--"): args.append(a)
        i += 1
    root = pathlib.Path(args[0]).resolve() if args else pathlib.Path.cwd()
    if not root.exists():
        print(f"not found: {root}"); return 2
    scan(root)
    fails = [c for c in CHECKS if c["level"] == "fail"]
    warns = [c for c in CHECKS if c["level"] == "warn"]
    score = score_of(fails, warns)
    passed = not fails and score >= min_score and not (strict and warns)
    gate_rc = None
    if with_gate:
        gate_rc = subprocess.run([sys.executable, str(SKILL_DIR/"scripts"/"gate.py"), "status"]).returncode
        passed = passed and gate_rc == 0
    if as_json:
        print(json.dumps({"root": str(root), "strict": strict, "score": score,
                          "min_score": min_score, "fails": fails, "warnings": warns,
                          "gate_status_rc": gate_rc, "pass": passed}, indent=2))
    else:
        for c in CHECKS:
            print(f"{c['level'].upper():4} [{c['rule']}] {c['file']}:{c['line']} {c['msg']}")
        print(f"\nscore {score}/100 (min {min_score}) · {len(fails)} fail, {len(warns)} warning"
              f" · {'STRICT' if strict else 'lenient'} — {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

```


## scripts/gate.py

```python
#!/usr/bin/env python3
"""Usage: gate.py init | next | check | status | reset | merge"""
import pathlib
import re
import subprocess
import sys

BRANCH = "muse-build"
TRIES = 3
SECRET = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}")
NEEDS_TEST = re.compile(r"src/main/.*(ViewModel|Repository|UseCase)[^/]*\.kt$")
IGNORE = ["build/", ".gradle/", "local.properties", "*.jks", "*.keystore", ".env"]


def git(*args, check=True):
    return subprocess.run(["git", "-c", "core.quotepath=false", *args], text=True,
                          errors="replace", capture_output=True, check=check).stdout.strip()


def tasks():
    path = pathlib.Path("tasks.txt")
    if not path.exists():
        sys.exit("tasks.txt not found. Run from the project root.")
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()]
    return [l for l in lines if l and not l.startswith("#")]


def init():
    if subprocess.run(["git", "rev-parse", "--git-dir"], capture_output=True).returncode:
        git("init", "-q")
    ignore = pathlib.Path(".gitignore")
    have = ignore.read_text().splitlines() if ignore.exists() else []
    ignore.write_text("\n".join(have + [l for l in IGNORE if l not in have]) + "\n")
    lessons = pathlib.Path("LESSONS.md")
    if not lessons.exists():
        lessons.write_text("# Lessons\n")
    git("add", "-A")
    git("commit", "-q", "--allow-empty", "-m", "start")
    current = git("branch", "--show-current")
    if current != BRANCH:
        git("config", "gate.base", current)
        if git("branch", "--list", BRANCH):
            git("switch", BRANCH)
        else:
            git("switch", "-c", BRANCH)
    print(f"Ready on branch {BRANCH}")


def count_tests(text):
    return len(re.findall(r"@Test\b", text)), len(re.findall(r"@Ignore\b", text))


def problems():
    """Check the staged changes. Returns a list of reasons to fail."""
    found = []
    changed = git("diff", "--cached", "--name-only", "--no-renames").splitlines()
    tests = ignored = 0
    for name in changed:
        old = git("show", f"HEAD:{name}", check=False)
        path = pathlib.Path(name)
        new = path.read_text(errors="replace") if path.is_file() else ""
        if SECRET.search(new):
            found.append(f"possible secret in {name}")
        if name.endswith((".kt", ".java")):
            tests += count_tests(new)[0] - count_tests(old)[0]
            ignored += count_tests(new)[1] - count_tests(old)[1]
            if "src/main/" in name:
                for mark in ("!!", "TODO(", "GlobalScope"):
                    if new.count(mark) > old.count(mark):
                        found.append(f"new {mark} in {name}")
    if tests < 0:
        found.append("tests were removed")
    if ignored > 0:
        found.append("tests were @Ignore'd")
    if any(NEEDS_TEST.search(n) for n in changed) and not any(
            "src/test/" in n or "src/androidTest/" in n for n in changed):
        found.append("ViewModel/Repository/UseCase changed without a test change")
    return found


def check(task, count):
    if git("branch", "--show-current") != BRANCH:
        sys.exit("Wrong branch. Run: gate.py init")
    tries = int(count.read_text()) if count.exists() else 0
    if tries >= TRIES:
        sys.exit("STOP: 3 failed tries. Ask the user. After their answer: gate.py reset")
    git("add", "-A")
    found = problems()
    if not found:
        gradle = "./gradlew" if pathlib.Path("gradlew").exists() else "gradle"
        result = subprocess.run(f"{gradle} testDebugUnitTest lintDebug assembleDebug",
                                shell=True, text=True, errors="replace",
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            print(result.stdout[-6000:])
            found = [f"build or tests failed (exit {result.returncode})"]
    if found:
        count.write_text(str(tries + 1))
        sys.exit(f"FAIL {tries + 1}/{TRIES}: {task}: " + "; ".join(found))
    git("add", "-A")
    git("commit", "-q", "--allow-empty", "-m", f"task: {task}")
    count.unlink(missing_ok=True)
    print(f"PASS: {task}")


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "next"
    if action not in ("init", "next", "check", "status", "reset", "merge"):
        sys.exit(__doc__)
    if action == "init":
        return init()
    done = git("log", "--format=%s").splitlines()
    all_tasks = tasks()
    todo = [t for t in all_tasks if f"task: {t}" not in done]
    count = pathlib.Path(git("rev-parse", "--git-dir")) / "gate_tries"
    if action == "status":
        print(f"{len(all_tasks) - len(todo)}/{len(all_tasks)} done")
    elif action == "reset":
        count.unlink(missing_ok=True)
    elif action == "merge":
        if todo or git("status", "--porcelain"):
            sys.exit("Not merged: unfinished tasks or uncommitted changes.")
        base = git("config", "gate.base")
        git("switch", base)
        git("merge", "--ff-only", BRANCH)
        print(f"Merged into {base}")
    elif not todo:
        print("ALL DONE")
    elif action == "next":
        print(f"TASK: {todo[0]}")
    else:
        check(todo[0], count)


if __name__ == "__main__":
    main()

```
