"""Take the rule for when to check for updates from Kanzonas-Site, its single source of truth.

When every Kanzonas app checks for updates by itself (the first start of the day, and 8 AM)
is kept in https://github.com/keithlyding/Kanzonas-Site, as updates/update_schedule.py, with
the standard it follows in updates/SPEC.md; it is never edited here. To bring in a new
version, after it's committed there:

    python tools/update_schedule_source.py <Kanzonas-Site commit>

It downloads updates/update_schedule.py at that commit (a full 40-character commit, so the
result can't change later), checks it's the schedule (it parses, with SCHEDULE_VERSION and
the functions the app calls), writes it unchanged to kanzonas/update_schedule.py, and records
where it came from in kanzonas/UPDATES_SOURCE.txt. tests/test_update_source.py checks the two
agree, so a copy edited here by hand fails the build. A new schedule is a user-facing change:
manual, version, CHANGELOG and release notes as AGENTS.md says.

    python tools/update_schedule_source.py --check   # is this copy the one the record names?
"""
import ast
import hashlib
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "keithlyding/Kanzonas-Site"
SITE_PATH = "updates/update_schedule.py"
SCHEDULE = os.path.join(ROOT, "kanzonas", "update_schedule.py")
RECORD = os.path.join(ROOT, "kanzonas", "UPDATES_SOURCE.txt")
MAX_BYTES = 128 * 1024
NEEDED = ("SCHEDULE_VERSION", "today_key", "start_check_due", "next_eight", "eight_due",
          "wait_ms")


def read_record():
    """{"repo": ..., "commit": ..., "path": ..., "sha256": ...} from kanzonas/UPDATES_SOURCE.txt."""
    out = {}
    with open(RECORD, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"(\w+):\s*(\S+)", line)
            if m:
                out[m.group(1)] = m.group(2)
    return out


def usable(data):
    """Problems with a file that isn't the schedule (empty when it is)."""
    try:
        tree = ast.parse(data.decode("utf-8"))
    except (UnicodeDecodeError, SyntaxError, ValueError) as e:
        return ["not Python: %s" % e]
    names = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    return ["it has no %s: not the update schedule" % n for n in NEEDED if n not in names]


def check():
    """Problems with this copy (empty when the schedule and the record agree)."""
    rec = read_record()
    with open(SCHEDULE, "rb") as f:
        data = f.read()
    problems = []
    if hashlib.sha256(data).hexdigest() != rec.get("sha256"):
        problems.append("kanzonas/update_schedule.py isn't the file kanzonas/UPDATES_SOURCE.txt "
                        "names: the update schedule comes from Kanzonas-Site "
                        "(tools/update_schedule_source.py)")
    return problems + usable(data)


def update(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("give the full 40-character Kanzonas-Site commit (git rev-parse HEAD)")
    url = f"https://raw.githubusercontent.com/{SITE}/{commit}/{SITE_PATH}"
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise SystemExit("the download is too big for the update schedule")
    problems = usable(data)
    if problems:
        raise SystemExit("\n".join(problems))
    with open(SCHEDULE, "wb") as f:
        f.write(data)
    with open(RECORD, "w", encoding="utf-8", newline="\n") as f:
        f.write("# When KanzonasPDF checks for updates comes from Kanzonas-Site, its single\n"
                "# source of truth. Written by tools/update_schedule_source.py: don't edit by\n"
                "# hand.\n"
                f"repo: https://github.com/{SITE}\n"
                f"commit: {commit}\n"
                f"path: {SITE_PATH}\n"
                f"sha256: {hashlib.sha256(data).hexdigest()}\n")
    problems = check()
    if problems:
        raise SystemExit("\n".join(problems))
    print("update schedule updated from %s at %s" % (SITE, commit[:7]))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        found = check()
        print("\n".join(found) or
              "the update schedule is Kanzonas-Site's (as kanzonas/UPDATES_SOURCE.txt records)")
        sys.exit(1 if found else 0)
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    update(sys.argv[1])
