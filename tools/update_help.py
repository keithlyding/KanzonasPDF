"""Take the help window from Kanzonas-Site, its single source of truth.

The window every Kanzonas app shows its user manual in is kept in
https://github.com/keithlyding/Kanzonas-Site, as help/help_window.py, with the rules for writing
a manual in help/SPEC.md; it is never edited here. To bring in a new version, after it's
committed there:

    python tools/update_help.py <Kanzonas-Site commit>

It downloads help/help_window.py at that commit (a full 40-character commit, so the result
can't change later), checks it's a help window (it parses, with TEMPLATE_VERSION and
ManualDialog), writes it unchanged to kanzonas/help_window.py, and records where it came from
in kanzonas/HELP_SOURCE.txt. tests/test_help_source.py checks the two agree, so a window edited
here by hand fails the build. A new window is a user-facing change: version, CHANGELOG and
release notes as AGENTS.md says.

    python tools/update_help.py --check   # is this copy the one the record names?
"""
import ast
import hashlib
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "keithlyding/Kanzonas-Site"
SITE_PATH = "help/help_window.py"
WINDOW = os.path.join(ROOT, "kanzonas", "help_window.py")
RECORD = os.path.join(ROOT, "kanzonas", "HELP_SOURCE.txt")
MAX_BYTES = 512 * 1024


def read_record():
    """{"repo": ..., "commit": ..., "path": ..., "sha256": ...} from kanzonas/HELP_SOURCE.txt."""
    out = {}
    with open(RECORD, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"(\w+):\s*(\S+)", line)
            if m:
                out[m.group(1)] = m.group(2)
    return out


def usable(data):
    """Problems with a file that isn't the help window (empty when it is)."""
    try:
        tree = ast.parse(data.decode("utf-8"))
    except (UnicodeDecodeError, SyntaxError, ValueError) as e:
        return ["not Python: %s" % e]
    names = set()
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    return ["it has no %s: not the help window" % n
            for n in ("TEMPLATE_VERSION", "ManualDialog") if n not in names]


def check():
    """Problems with this copy (empty when the window and the record agree)."""
    rec = read_record()
    with open(WINDOW, "rb") as f:
        data = f.read()
    problems = []
    if hashlib.sha256(data).hexdigest() != rec.get("sha256"):
        problems.append("kanzonas/help_window.py isn't the file kanzonas/HELP_SOURCE.txt "
                        "names: the help window comes from Kanzonas-Site "
                        "(tools/update_help.py)")
    return problems + usable(data)


def update(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("give the full 40-character Kanzonas-Site commit (git rev-parse HEAD)")
    url = f"https://raw.githubusercontent.com/{SITE}/{commit}/{SITE_PATH}"
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise SystemExit("the download is too big for the help window")
    problems = usable(data)
    if problems:
        raise SystemExit("\n".join(problems))
    with open(WINDOW, "wb") as f:
        f.write(data)
    with open(RECORD, "w", encoding="utf-8", newline="\n") as f:
        f.write("# KanzonasPDF's help window comes from Kanzonas-Site, its single source of\n"
                "# truth. Written by tools/update_help.py: don't edit by hand.\n"
                f"repo: https://github.com/{SITE}\n"
                f"commit: {commit}\n"
                f"path: {SITE_PATH}\n"
                f"sha256: {hashlib.sha256(data).hexdigest()}\n")
    problems = check()
    if problems:
        raise SystemExit("\n".join(problems))
    print("help window updated from %s at %s" % (SITE, commit[:7]))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        found = check()
        print("\n".join(found) or
              "the help window is Kanzonas-Site's (as kanzonas/HELP_SOURCE.txt records)")
        sys.exit(1 if found else 0)
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    update(sys.argv[1])
