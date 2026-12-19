# Open items for the SmechOS-ification

These are known and not done yet.

1. **`kde-settings`: done, with follow-ups.** It is patched, not replaced (`patches/kde-settings/`). The patch
   removes the Fedora look-and-feel directories and the default that pointed at them, the start-here icon script,
   the About page logo, the Fedora bookmarks, the Fedora wallpaper for the login and lock screens, the Fedora
   Matrix room in NeoChat, Fedora's MIME overrides, pinned launcher favorites, startup and exit sounds and the
   wheel-group clock policy, plus the SDDM and `initial-setup` pieces. The environment scripts, PAM files for the
   screen locker, fonts and Qt settings stay. The four binary packages were built locally without build
   dependencies and unpacked: the only remaining mentions of Fedora are the KDE SIG's copyright and author
   notices, which must stay. Follow-ups: check at a real first login that the session environment comes up
   without the dropped defaults (the login manager's wallpaper falls back to the stock KDE one), and decide
   whether the wheel-group clock policy should come back as a SmechOS choice.
2. **`smechos-release`** is a first draft. Open: whether `/etc/fedora-release` and `/etc/redhat-release`
   compatibility files are needed, a real home URL and support URLs for os-release, and a rebuild so that `%dist`
   is `.smech1` (the first build runs in a Fedora buildroot).
3. **Default theme and wallpaper.** With Fedora's look-and-feel, wallpapers and logos removed, the stock KDE
   defaults (Breeze, the wallpapers from `plasma-workspace-wallpapers`) apply. Plymouth's remaining themes may
   still expect a logo package; check at boot.
4. **Dropped patches that might matter.** Everything dropped is listed in the PROVENANCE files. Two to watch:
   KWin's backported screencast fix and the PackageKit backend workarounds in Discover (Discover gets an spk
   backend, so the second is expected).
5. **Build check.** Only `kde-settings` has been built so far (locally, without build dependencies). The other
   edited recipes were only checked to still parse; a real build is the test, especially for the packages that
   lost patches.
6. **Unreferenced files.** Some recipes (for example `plasma-workspace`) contain patch files that Fedora left in
   the directory without applying them. They are unchanged and harmless.
7. **Login manager.** SmechOS uses Plasma Login Manager, not SDDM. `sddm` is excluded, the SDDM-only subpackages
   (`sddm-breeze`, `sddm-wayland-plasma`, and in `kde-settings` the `sddm` and `plasmalogin` ones) are removed.
   Fedora's two patches to `plasma-login-manager` (environment file handling and an rpm-ostree workaround) were
   dropped; check at the first login test that the session environment still comes up.

8. **fastfetch.** The original SmechOS fastfetch files ship as `smechos-fastfetch` (config + logo in `/etc/xdg/fastfetch`); Fedora's `fastfetch` stays unmodified. `fastfetch` itself is not imported yet (add it to the import list). The config's Packages line still calls `spk`; check it against spk 2.7.0 (RPM mode).

9. **Layout (planned, later).** All recipe folders will move into a `packages/` folder, here and in `smechos-rpm-recipes-upstream-rebuild`, so the root stops being cluttered. The import bot, the Copr tools (`plan.py`, `srpm-script.sh`, `drive.py`), the helper `tools/` and the docs all assume `<package>/` at the root today and change together when this happens.
