# smechos-rpm-recipes

The RPM recipes (spec files, patches, sources lists) that SmechOS builds. SmechOS is a permanent fork of
Fedora Rawhide: we rebuild Fedora's source packages with a small, documented delta. This repository holds
the recipes **with** that delta. The unmodified Fedora recipes live in
[smechos-rpm-recipes-upstream-rebuild](https://github.com/Smech-Labs/smechos-rpm-recipes-upstream-rebuild);
the difference between the two repositories is exactly what SmechOS changed.

Status: staging. Nothing here is built by a public pipeline yet.

## Branches

| Branch            | Meaning |
| ----------------- | ------- |
| `rolling-testing` | New and updated recipes land here first. Built into the `rolling-testing` repositories. |
| `rolling`         | Promoted recipes, after the holding period and the promotion gate. |

These are release branches, like Rawhide and f45 in Fedora. Both are bleeding-edge; `rolling` is the same
stream a few days to two weeks later and gated, not a stable release. A change to a recipe is committed
to `rolling-testing`; promotion to `rolling` follows the policy in the SmechOS design document.

## Layout

This repository is an overlay on `smechos-rpm-recipes-upstream-rebuild`: a package is here only if SmechOS
changes it or adds it. A package that is not here is built unmodified from the upstream-rebuild repository,
unless it is named in `excluded.txt` (Fedora identity packages SmechOS does not ship).

One directory per source package:

```
<package>/
  <package>.spec     the recipe
  *.patch            patches, each with a header saying why (see below)
  sources            checksums of the source archives (archives themselves are not stored here)
  PROVENANCE         where this recipe came from and what we changed
```

## PROVENANCE

```
upstream-repo:   smechos-rpm-recipes-upstream-rebuild
upstream-commit: <commit of the Fedora recipe this was derived from>
fedora-nvr:      <name-version-release as built by Fedora>
dist:            .smech1
delta:           none | branding | build-fix | integration | version-source
notes:           one line per change, with the patch it lives in
```

## What we change, and what we never do

Every difference from Fedora's recipe falls into one class:

| Class | Meaning | Fate |
| ----- | ------- | ---- |
| `branding` | Fedora logos, names, default wallpapers, URLs, KDE SIG defaults | Dropped or replaced by the SmechOS equivalent. Plasma is built from upstream KDE tarballs. |
| `build-fix` | Needed to build or run on our toolchain | Kept small and sent upstream (to Fedora or the project). |
| `integration` | PAM, polkit, SDDM, SELinux and similar glue | Kept, documented, reviewed against Fedora's version each rebase. |
| `version-source` | The source archive differs from Fedora's (for example vanilla KDE tarballs) | Recorded with the archive checksum. |
| `vanilla` | A change Fedora or the Fedora KDE SIG made to upstream behavior (not artwork or names) | Dropped: SmechOS ships stock upstream behavior. |

We do **not** change ABI or behavior that software built for Fedora or RHEL depends on. ABI and
bug-for-bug compatibility with Fedora is a requirement of the promotion gate.

## Patch header

Every patch starts with:

```
Class:      branding | build-fix | integration
Reason:     why the change exists, in a sentence or two
Upstream:   URL of the upstream report or patch, or "not applicable" (branding)
Origin:     Fedora recipe commit it was derived from, or "SmechOS"
```

## Tools

`tools/scan-branding.py` scans a recipes checkout for Fedora branding, non-vanilla themes and Fedora KDE SIG
changes (read-only). `tools/smechosify.py` applies the changes listed in `tools/smechosify.json` to Fedora's
recipes, writes `PROVENANCE` for each package and checks that every edited spec still parses. The data file
holds every change with its reason; nothing is edited by hand.

## Credits

The recipes originate from the Fedora Project's package repositories and the Fedora KDE SIG, and from the
upstream projects they package. See `CREDITS.md`. Recipes keep their original licenses; Fedora's spec files
are MIT-licensed, and so are our changes to them unless a file says otherwise.

## Contributions

This repository is public to read, but development is closed until SmechOS RC5 is released: outside
contributions (pull requests, patches, issues) are not being accepted for now. Commits by the maintainers are
signed off (`git commit -s`, see `DCO.md`) and say which package and which class of change they make.
