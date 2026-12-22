#!/usr/bin/env python3
"""Scan imported Fedora recipes for Fedora branding, non-vanilla themes and Fedora KDE SIG changes.

Read-only. Usage: scan-branding.py <recipes-checkout> [--json report.json] [--md report.md]

For every package directory it records which of these it finds:
  kde        the recipe builds software from KDE (download.kde.org, invent.kde.org)
  patches    Patch lines (for KDE packages these are Fedora KDE SIG changes)
  localsrc   Source files shipped in the recipe directory (not downloaded): configuration, PAM files, branding
  deps       dependencies on concrete Fedora branding packages
  text       the word "Fedora" in Summary or %description
  urls       Fedora and Red Hat URLs (bugzilla, fedoraproject.org) in header fields
  theme      theme, wallpaper, logo and login screen content
  compat     distribution conditionals (%{?fedora}, %{?rhel}); counted, never changed
and suggests an action: replace, vanilla-kde, deps, review or none.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOW = [re.compile(l.strip()) for l in open(os.path.join(HERE, "branding-allowlist.txt")) if l.strip() and not l.startswith("#")]

# Whole packages whose purpose is Fedora identity. They are replaced, not edited.
REPLACE = re.compile(r"^(fedora-(release.*|logos|repos|gpg-keys|workstation-repositories|flathub-remote|third-party|bookmarks|backgrounds.*|obsolete-packages|chromium-config.*|kde-.*)|f\d+-backgrounds.*|desktop-backgrounds.*|generic-.*|fedora-.*-theme.*)$")
THEME_NAME = re.compile(r"(theme|backgrounds?|wallpapers?|logos?|splash|lookandfeel|plymouth|sddm-theme|grub2?-theme)", re.I)
DEP_TAG = re.compile(r"^(Build)?(Requires|Recommends|Suggests|Supplements|Enhances|Conflicts|Obsoletes)(\(\w+\))?:\s*(.*)$")
FEDORA_DEP = re.compile(r"\b(fedora-[A-Za-z0-9_.+-]+|f\d+-backgrounds[\w-]*|desktop-backgrounds[\w-]*|generic-(logos|release)[\w-]*|redhat-(logos|release)[\w-]*)")
URL_BRAND = re.compile(r"(bugzilla\.redhat\.com|fedoraproject\.org|redhat\.com/(wiki|docs)|fedorapeople\.org|fedoraproject\.org/wiki)")
THEME_FILES = re.compile(r"(/usr/share/(backgrounds|wallpapers|plymouth/themes|sddm/themes|plasma/look-and-feel|plasma/desktoptheme|grub|pixmaps/fedora)|look-and-feel|lookandfeel|desktoptheme|plymouth)")


CFG = json.load(open(os.path.join(HERE, "smechosify.json")))
THEME_OK = set(CFG.get("upstream_themes", []))
KEPT = CFG.get("kept_patches", {})


def allowed(line):
    return any(r.search(line) for r in ALLOW)


def scan(path, name):
    specs = [f for f in os.listdir(path) if f.endswith(".spec")]
    if not specs:
        return None
    spec = os.path.join(path, name + ".spec") if name + ".spec" in specs else os.path.join(path, specs[0])
    lines = open(spec, errors="replace").read().splitlines()
    r = {"name": name, "spec": os.path.basename(spec), "kde": False, "patches": [], "localsrc": [], "deps": [], "text": [], "urls": [], "theme": [], "compat": 0, "allowed": 0}
    section = "header"
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        m = re.match(r"^%(description|package|prep|build|install|check|files|changelog|pre|post|preun|postun|posttrans|triggerin|triggerun)\b", line)
        if m:
            section = m.group(1)
        if line.startswith("#"):
            continue
        if section == "changelog":
            continue
        if re.search(r"%\{\??(fedora|rhel|el\d+)|%if\s+0%\{\?(fedora|rhel)", line):
            r["compat"] += 1
        tag = re.match(r"^(\w+?)(\d*):\s*(.*)$", line)
        if section in ("header", "package") and tag:
            t, n, v = tag.group(1), tag.group(2), tag.group(3)
            if t in ("Source", "URL") and "kde.org" in v and n in ("", "0"):
                r["kde"] = True
            if t == "Patch":
                r["patches"].append({"line": i, "tag": t + n, "file": v})
            if t == "Source" and n not in ("", "0") and "://" not in v and not v.startswith("%{url}") and not v.startswith("%{"):
                r["localsrc"].append({"line": i, "tag": t + n, "file": v})
            if t in ("Source", "URL") and URL_BRAND.search(v):
                (r["allowed"] if allowed(line) else 0)
                r["urls"].append({"line": i, "text": line[:160]})
        d = DEP_TAG.match(line) or (re.match(r"^(Provides):\s*(.*)$", line) and None)
        if section in ("header", "package") and d and FEDORA_DEP.search(d.group(4)):
            if allowed(line):
                r["allowed"] += 1
            else:
                r["deps"].append({"line": i, "text": line[:160]})
        if (section in ("description",) or line.startswith("Summary")) and re.search(r"\bFedora\b", line):
            if allowed(line):
                r["allowed"] += 1
            else:
                r["text"].append({"line": i, "text": line[:160]})
        if section == "files" and THEME_FILES.search(line):
            r["theme"].append({"line": i, "text": line[:160]})
    if THEME_NAME.search(name) and not r["theme"] and name not in THEME_OK:
        r["theme"].append({"line": 0, "text": "package name suggests theme/logo/background content"})
    # Suggested action.
    if REPLACE.match(name):
        r["action"] = "replace"
    elif r["kde"] and any(os.path.basename(p["file"].replace("%{name}", name)) not in KEPT.get(name, {}) for p in r["patches"]):
        r["action"] = "vanilla-kde"
    elif r["deps"]:
        r["action"] = "deps"
    elif r["text"] or r["urls"] or r["theme"] or (r["kde"] and r["localsrc"]):
        r["action"] = "review"
    else:
        r["action"] = "none"
    return r


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = sys.argv[1]
    out_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    out_md = sys.argv[sys.argv.index("--md") + 1] if "--md" in sys.argv else None
    results = []
    if os.path.isdir(os.path.join(root, "packages")):
        root = os.path.join(root, "packages")
    for name in sorted(os.listdir(root)):
        p = os.path.join(root, name)
        if os.path.isdir(p) and not name.startswith("."):
            r = scan(p, name)
            if r:
                results.append(r)
    counts = {}
    for r in results:
        counts[r["action"]] = counts.get(r["action"], 0) + 1
    if out_json:
        json.dump(results, open(out_json, "w"), indent=1)
    md = ["# Branding scan", "", "Packages scanned: %d. KDE-sourced: %d." % (len(results), sum(1 for r in results if r["kde"])), ""]
    md += ["| Action | Packages |", "| --- | ---: |"] + ["| %s | %d |" % (k, counts[k]) for k in ("replace", "vanilla-kde", "deps", "review", "none") if k in counts] + [""]
    for act, title in (("replace", "Replaced as a whole (Fedora identity packages)"), ("vanilla-kde", "KDE packages with Fedora patches (made stock)"), ("deps", "Dependencies on Fedora branding packages"), ("review", "Needs review")):
        rs = [r for r in results if r["action"] == act]
        if not rs:
            continue
        md += ["## " + title, ""]
        for r in rs:
            bits = []
            for k in ("patches", "localsrc", "deps", "text", "urls", "theme"):
                if r[k]:
                    bits.append("%s %d" % (k, len(r[k])))
            md.append("- `%s`: %s" % (r["name"], ", ".join(bits) or "name only"))
        md.append("")
    if out_md:
        open(out_md, "w").write("\n".join(md) + "\n")
    print("scanned %d packages: %s" % (len(results), ", ".join("%s=%d" % (k, v) for k, v in sorted(counts.items()))))
    print("kde-sourced: %d; with patches: %d; patches in total: %d" % (sum(1 for r in results if r["kde"]), sum(1 for r in results if r["kde"] and r["patches"]), sum(len(r["patches"]) for r in results if r["kde"])))


main()
