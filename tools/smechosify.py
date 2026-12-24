#!/usr/bin/env python3
"""Apply SmechOS's changes (smechosify.json) to Fedora's recipes.

Usage: smechosify.py <upstream-checkout> <recipes-checkout> [--commit] [--only pkg ...]

For every package named in smechosify.json it copies Fedora's recipe from the upstream checkout into the
recipes checkout, applies the edits, writes PROVENANCE, and checks that the edited spec still parses
(rpmspec -P, compared with the original). With --commit each package becomes one commit.
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECTION = re.compile(r"^%(package|description|prep|generate_buildrequires|conf|build|install|check|files|changelog|pre|post|preun|postun|pretrans|posttrans|preuntrans|postuntrans|triggerprein|triggerin|triggerun|triggerpostun|verifyscript|sepolicy|filetriggerin|filetriggerun|transfiletriggerin|transfiletriggerun)\b(.*)$")
SUBPKG_KINDS = {"package", "description", "files", "pre", "post", "preun", "postun", "pretrans", "posttrans", "preuntrans", "postuntrans", "triggerprein", "triggerin", "triggerun", "triggerpostun", "verifyscript", "sepolicy"}


def split_sections(lines):
    secs, cur = [], ["header", "", []]
    for l in lines:
        m = SECTION.match(l)
        if m:
            secs.append(cur)
            cur = [m.group(1), m.group(2).strip(), [l]]
        else:
            cur[2].append(l)
    secs.append(cur)
    return secs


def subpackage_name(main, args):
    toks = args.split()
    if "-n" in toks and toks.index("-n") + 1 < len(toks):
        return toks[toks.index("-n") + 1]
    plain = [t for t in toks if not t.startswith("-")]
    return main + "-" + plain[0] if plain else None


def subpackage_matches(main, kind, args, target):
    name = subpackage_name(main, args)
    return name is not None and (name == target or name == main + "-" + target)


ATTR = re.compile(r"^%(config(\([^)]*\))?|attr\([^)]*\)|ghost|lang\([^)]*\)|verify\([^)]*\)|defattr\([^)]*\))\s+")


def files_to_rm(body):
    """The paths a %files section lists, as `rm -rf %{buildroot}<path>` lines. Directories (%dir) and
    documentation tags are skipped, so a directory shared with another package is never removed."""
    out = []
    for l in body[1:]:
        t = l.strip()
        if not t or t.startswith("#") or re.match(r"^%(if|ifarch|ifnarch|else|elif|endif|dir|doc|license|exclude|docdir)\b", t):
            continue
        while True:
            m = ATTR.match(t)
            if not m:
                break
            t = t[m.end():]
        if t.startswith("%{") or t.startswith("/"):
            out.append("rm -rf %{buildroot}" + t)
    return out


def add_to_install(lines, rm_lines, note):
    """Append rm lines at the end of %install (before the next section)."""
    start = next((i for i, l in enumerate(lines) if l.startswith("%install")), None)
    if start is None or not rm_lines:
        return lines, False
    end = next((j for j in range(start + 1, len(lines)) if SECTION.match(lines[j])), len(lines))
    return lines[:end] + ["# SmechOS: " + note] + rm_lines + [""] + lines[end:], True


def balanced(lines):
    depth = 0
    for l in lines:
        s = l.strip()
        if re.match(r"^%(if|ifarch|ifnarch|ifos|ifnos)\b", s):
            depth += 1
        elif re.match(r"^%endif\b", s):
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def drop_patch(lines, fname, specdir, pkg=""):
    """Remove the PatchN line(s) naming fname and the %patch applications of that number."""
    nums, out = [], []
    for l in lines:
        m = re.match(r"^Patch(\d*):\s*(\S.*?)\s*$", l)
        if m and os.path.basename(m.group(2).replace("%{name}", pkg)) == fname:
            nums.append(int(m.group(1) or 0))
            continue
        out.append(l)
    if not nums:
        return None
    res = []
    for l in out:
        if any(re.match(r"^%patch\s*(-[A-Za-z]*\s+)*-P\s*" + str(n) + r"\b", l) or re.match(r"^%patch" + str(n) + r"\b", l) for n in nums):
            continue
        res.append(l)
    return res


def run_rpmspec(path):
    r = subprocess.run(["rpmspec", "-P", path], capture_output=True, text=True)
    return r.returncode, r.stdout


def process(name, cfg, up, rc):
    src, dst = os.path.join(up, "packages", name), os.path.join(rc, "packages", name)
    if not os.path.isdir(src):
        return None, ["%s: not in the upstream checkout" % name]
    problems, changes = [], []
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    specname = name + ".spec" if os.path.exists(os.path.join(dst, name + ".spec")) else [f for f in os.listdir(dst) if f.endswith(".spec")][0]
    spec = os.path.join(dst, specname)
    orig = open(os.path.join(src, specname), errors="replace").read().split("\n")
    lines = list(orig)
    for fname, (cls, reason) in cfg["drop_patches"].get(name, {}).items():
        new = drop_patch(lines, fname, dst, name)
        if new is None:
            problems.append("%s: patch %s is not in the spec any more" % (name, fname))
            continue
        lines = new
        still = [l for l in lines if re.match(r"^Patch\d*:", l) and os.path.basename(l.split(":", 1)[1].strip().replace("%{name}", name)) == fname]
        if not still and os.path.exists(os.path.join(dst, fname)):
            os.remove(os.path.join(dst, fname))
        changes.append((cls, "dropped patch %s: %s" % (fname, reason)))
    for item in cfg.get("replace", {}).get(name, []):
        if item["old"] not in lines:
            problems.append("%s: line %r is not in the spec any more" % (name, item["old"]))
            continue
        lines = [item["new"] if l == item["old"] else l for l in lines]
        changes.append((item["class"], "changed %s to %s: %s" % (item["old"], item["new"], item["reason"])))
    for item in cfg.get("drop_blocks", {}).get(name, []):
        start = next((i for i, l in enumerate(lines) if re.search(item["start"], l)), None)
        end = None if start is None else next((j for j in range(start, len(lines)) if re.search(item["end"], lines[j])), None)
        if end is None:
            problems.append("%s: no block from %r to %r" % (name, item["start"], item["end"]))
            continue
        lines = lines[:start] + lines[end + 1:]
        changes.append((item["class"], "removed %d line(s): %s" % (end - start + 1, item["reason"])))
    for fname in cfg.get("drop_files", {}).get(name, []):
        path, srcs = os.path.join(dst, fname), os.path.join(dst, "sources")
        if os.path.exists(path):
            os.remove(path)
        if os.path.exists(srcs):
            text = open(srcs).read().splitlines(True)
            with open(srcs, "w", newline="\n") as f:
                f.writelines(l for l in text if "(%s)" % fname not in l and not l.rstrip().endswith("  " + fname))
    for item in cfg["drop_lines"].get(name, []):
        rx = re.compile(item["pattern"])
        secs, kept, n = split_sections(lines), [], 0
        out = []
        for kind, args, body in secs:
            if kind == "changelog":
                out += body
                continue
            for l in body:
                if not l.lstrip().startswith("#") and rx.search(l):
                    n += 1
                    continue
                out.append(l)
        if n == 0:
            problems.append("%s: no line matches %r" % (name, item["pattern"]))
        else:
            changes.append((item["class"], "removed %d line(s) matching %s: %s" % (n, item["pattern"], item["reason"])))
        lines = out
    for item in cfg["remove_subpackages"].get(name, []):
        secs, out, n = split_sections(lines), [], 0
        removed_names = set()
        rm_lines = []
        for kind, args, body in secs:
            if kind in SUBPKG_KINDS and subpackage_matches(name, kind, args, item["name"]):
                n += 1
                removed_names.add(subpackage_name(name, args))
                if kind == "files":
                    rm_lines += files_to_rm(body)
                # Keep the conditional structure around the section (an empty %if block is valid) so that
                # the %if/%endif lines still pair with the same neighbours; drop only the content.
                out += [l for l in body if re.match(r"^\s*%(if|ifarch|ifnarch|ifos|ifnos|elif|else|endif)\b", l)]
                continue
            out += body
        if n == 0:
            problems.append("%s: subpackage %s not found" % (name, item["name"]))
        else:
            changes.append((item["class"], "removed subpackage %s (%d sections): %s" % (item["name"], n, item["reason"])))
        lines = out
        if rm_lines:
            lines, done = add_to_install(lines, rm_lines, "files of the removed subpackage %s are not shipped" % item["name"])
            if not done:
                problems.append("%s: could not add the clean-up of %s to %%install" % (name, item["name"]))
        # Nothing left in the spec may still point at the removed subpackage.
        for rn in removed_names:
            rx = re.compile(r"(?<![\w.+-])" + re.escape(rn) + r"(?![\w.+-])")
            in_changelog = False
            for l in lines:
                if l.startswith("%changelog"):
                    in_changelog = True
                if not in_changelog and not l.lstrip().startswith("#") and rx.search(l):
                    problems.append("%s: still refers to the removed subpackage %s: %s" % (name, rn, l.strip()[:90]))
    for item in cfg.get("add_patches", {}).get(name, []):
        srcpatch = os.path.join(HERE, "..", "patches", name, item["file"])
        if not os.path.exists(srcpatch):
            problems.append("%s: patch file %s is missing" % (name, srcpatch))
            continue
        shutil.copy(srcpatch, os.path.join(dst, item["file"]))
        idx = max((i for i, l in enumerate(lines) if re.match(r"^Source\d*:", l)), default=None)
        if idx is None:
            problems.append("%s: no Source line to put the patch after" % name)
            continue
        lines.insert(idx + 1, "Patch%d: %s" % (item.get("number", 900), item["file"]))
        changes.append((item["class"], "added patch %s: %s" % (item["file"], item["reason"])))
    for fname, (cls, reason) in cfg["kept_patches"].get(name, {}).items():
        if not any(re.match(r"^Patch\d*:", l) and os.path.basename(l.split(":", 1)[1].strip().replace("%{name}", name)) == fname for l in lines):
            problems.append("%s: kept patch %s is not in the spec" % (name, fname))
        changes.append((cls, "kept patch %s: %s" % (fname, reason)))
    if not balanced(lines):
        problems.append("%s: %%if/%%endif no longer balanced; not written" % name)
        shutil.rmtree(dst)
        return None, problems
    open(spec, "w").write("\n".join(lines))
    # The edited spec must parse as well as the original did.
    code0, out0 = run_rpmspec(os.path.join(src, specname))
    code1, out1 = run_rpmspec(spec)
    if code0 == 0 and code1 != 0:
        problems.append("%s: the edited spec no longer parses (rpmspec -P)" % name)
    if code0 == 0 and code1 == 0:
        for fname in cfg["drop_patches"].get(name, {}):
            if fname in out1:
                problems.append("%s: %s is still referenced after the edit" % (name, fname))
    if not any(not t.startswith("kept patch") for c, t in changes):
        # Nothing was changed (only notes about patches that stay): the recipe is identical to Fedora's,
        # so it does not belong in the overlay.
        shutil.rmtree(dst)
        return [], problems
    write_provenance(name, src, dst, changes)
    return changes, problems


def write_provenance(name, src, dst, changes):
    rec = {}
    p = os.path.join(src, "FEDORA-COMMIT")
    if os.path.exists(p):
        for l in open(p):
            if ": " in l:
                k, v = l.rstrip("\n").split(": ", 1)
                rec[k] = v
    classes = sorted({c for c, _ in changes if not c.startswith("kept")})
    delta = sorted({c for c, t in changes if not t.startswith("kept patch")})
    out = ["upstream-repo:   smechos-rpm-recipes-upstream-rebuild",
           "upstream-commit: %s" % rec.get("commit", "unknown"),
           "fedora-source:   %s (%s)" % (rec.get("repository", "unknown"), rec.get("branch", "rawhide")),
           "dist:            .smech1",
           "delta:           %s" % (", ".join(delta) or "none"),
           "changes:"]
    out += ["  - %s: %s" % (c, t) for c, t in changes]
    open(os.path.join(dst, "PROVENANCE"), "w").write("\n".join(out) + "\n")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    up, rc = sys.argv[1], sys.argv[2]
    cfg = json.load(open(os.path.join(HERE, "smechosify.json")))
    only = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else None
    names = sorted(set(cfg["drop_patches"]) | set(cfg["drop_lines"]) | set(cfg["remove_subpackages"]) | set(cfg["kept_patches"]) | set(cfg.get("add_patches", {})))
    if only:
        names = [n for n in names if n in only]
    bad = 0
    for n in names:
        changes, problems = process(n, cfg, up, rc)
        for pr in problems:
            print("PROBLEM:", pr)
        if changes is None:
            bad += 1
            continue
        if problems:
            bad += 1
        dropped = sum(1 for c, t in changes if not t.startswith("kept patch"))
        if not changes or dropped == 0:
            print("%-22s unchanged (only kept patches); not in the overlay" % n)
            continue
        print("%-22s %d change(s), %d kept patch(es)" % (n, dropped, len(changes) - dropped))
        if "--commit" in sys.argv and not problems:
            classes = sorted({c for c, t in changes if not t.startswith("kept patch")})
            msg = "%s: SmechOS-ify (%s)\n\n%s\n\nAssisted-by: Claude Sonnet 5.5\nSigned-off-by: Smech <smech@smech.xyz>\n" % (n, ", ".join(classes), "\n".join("- %s: %s" % (c, t) for c, t in changes))
            subprocess.run(["git", "-C", rc, "add", "--", os.path.join("packages", n)], check=True)
            if subprocess.run(["git", "-C", rc, "diff", "--cached", "--quiet"]).returncode != 0:
                subprocess.run(["git", "-C", rc, "commit", "-q", "-m", msg], check=True)
    sys.exit(1 if bad else 0)


main()
