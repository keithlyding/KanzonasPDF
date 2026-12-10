"""Take the help window's template from Kanzonas-Site, its single source of truth.

How every Kanzonas app's user manual looks (its colors, text sizes and style sheet) is kept in
https://github.com/keithlyding/Kanzonas-Site, in help/template.json, with the rules for writing
a manual in help/SPEC.md; it is never edited here. To bring in a new version, after it's
committed there:

    python tools/update_help_template.py <Kanzonas-Site commit>

It downloads help/template.json at that commit (a full 40-character commit, so the result can't
change later), checks it's a template the help window can use, writes it unchanged to
kanzonas/help_template.json, and records where it came from in assets/HELP_SOURCE.txt.
tests/test_help_template.py checks the two agree, so a template edited here by hand fails the
build. A new template is a user-facing change: version, CHANGELOG and release notes as
AGENTS.md says.

    python tools/update_help_template.py --check   # is this copy the one the record names?
"""
import hashlib
import json
import os
import re
import string
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "keithlyding/Kanzonas-Site"
SITE_PATH = "help/template.json"
TEMPLATE = os.path.join(ROOT, "kanzonas", "help_template.json")
RECORD = os.path.join(ROOT, "assets", "HELP_SOURCE.txt")
MAX_BYTES = 256 * 1024
COLORS = {"accent", "tipbg", "tip", "key", "gray", "found", "here"}


def read_record():
    """{"commit": ..., "path": ..., "sha256": ...} from assets/HELP_SOURCE.txt."""
    out = {}
    with open(RECORD, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"(\w+):\s*(\S+)", line)
            if m:
                out[m.group(1)] = m.group(2)
    return out


def usable(data):
    """Problems with template bytes the help window can't use (empty when it can)."""
    try:
        t = json.loads(data.decode("utf-8"))
        sizes, colors = t["sizes"], t["colors"]
        lines = t["style_sheet"]
    except (UnicodeDecodeError, ValueError, KeyError, TypeError) as e:
        return ["not a help template: %s" % e]
    problems = []
    for theme in ("light", "dark"):
        missing = COLORS - set(colors.get(theme, {}))
        if missing:
            problems.append("the %s colors lack %s" % (theme, ", ".join(sorted(missing))))
    if sizes.get("default_pt") not in sizes.get("steps_pt", []):
        problems.append("the default text size isn't one of its sizes")
    values = dict.fromkeys(COLORS, "#000000")
    values.update(size=11, h1=22, h2=20, h3=14, h3_gap=22, small=10, large=12)
    try:
        string.Template("\n".join(lines)).substitute(values)
    except (KeyError, ValueError) as e:
        problems.append("the style sheet has a placeholder the window doesn't fill: %s" % e)
    return problems


def check():
    """Problems with this copy (empty when the template and the record agree)."""
    rec = read_record()
    data = open(TEMPLATE, "rb").read()
    problems = []
    if hashlib.sha256(data).hexdigest() != rec.get("sha256"):
        problems.append("kanzonas/help_template.json isn't the file assets/HELP_SOURCE.txt "
                        "names: the help template comes from Kanzonas-Site "
                        "(tools/update_help_template.py)")
    return problems + usable(data)


def update(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("give the full 40-character Kanzonas-Site commit (git rev-parse HEAD)")
    url = f"https://raw.githubusercontent.com/{SITE}/{commit}/{SITE_PATH}"
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise SystemExit("the download is too big for a help template")
    problems = usable(data)
    if problems:
        raise SystemExit("\n".join(problems))
    with open(TEMPLATE, "wb") as f:
        f.write(data)
    with open(RECORD, "w", encoding="utf-8", newline="\n") as f:
        f.write("# KanzonasPDF's help template comes from Kanzonas-Site, its single source of\n"
                "# truth. Written by tools/update_help_template.py: don't edit by hand.\n"
                f"repo: https://github.com/{SITE}\n"
                f"commit: {commit}\n"
                f"path: {SITE_PATH}\n"
                f"sha256: {hashlib.sha256(data).hexdigest()}\n")
    problems = check()
    if problems:
        raise SystemExit("\n".join(problems))
    print("help template updated from %s at %s" % (SITE, commit[:7]))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        found = check()
        print("\n".join(found) or
              "the help template is Kanzonas-Site's (as assets/HELP_SOURCE.txt records)")
        sys.exit(1 if found else 0)
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    update(sys.argv[1])
