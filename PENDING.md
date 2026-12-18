# Open items for the SmechOS-ification

These are known and not done yet.

1. **`kde-settings`** (Fedora's KDE defaults, including the default look-and-feel, wallpaper and login screen
   settings): not changed. It builds from a tarball hosted on Fedora's forge, so its contents are not visible in
   the recipe. It needs the tarball inspected, then either a stripped SmechOS version or a replacement that keeps
   the integration pieces (session environment, login manager configuration) and drops the Fedora theming.
   `plasma-workspace` still requires `kde-settings-plasma` until this is decided.
2. **`smechos-release`** is a first draft. Open: whether `/etc/fedora-release` and `/etc/redhat-release`
   compatibility files are needed, a real home URL and support URLs for os-release, and a rebuild so that `%dist`
   is `.smech1` (the first build runs in a Fedora buildroot).
3. **Default theme and wallpaper.** With Fedora's look-and-feel, wallpapers and logos removed, the stock KDE
   defaults (Breeze, the wallpapers from `plasma-workspace-wallpapers`) apply. Plymouth's remaining themes may
   still expect a logo package; check at boot.
4. **Dropped patches that might matter.** Everything dropped is listed in the PROVENANCE files. Two to watch:
   KWin's backported screencast fix and the PackageKit backend workarounds in Discover (Discover gets an spk
   backend, so the second is expected).
5. **Build check.** None of the edited recipes has been built yet; the tool only verifies that each spec still
   parses. A build is the real test, especially for the packages that lost patches.
6. **Unreferenced files.** Some recipes (for example `plasma-workspace`) contain patch files that Fedora left in
   the directory without applying them. They are unchanged and harmless.
7. **Login manager.** SmechOS uses Plasma Login Manager, not SDDM. `sddm` is excluded, and the SDDM-only
   subpackages `sddm-breeze` and `sddm-wayland-plasma` are removed. `kde-settings` still has an `sddm`
   subpackage (it requires `sddm`) and `plasma-login-manager` requires `kde-settings-plasma`; both are decided
   when `kde-settings` is stripped (item 1). Fedora's two patches to `plasma-login-manager` (environment file
   handling and an rpm-ostree workaround) were dropped; check at the first login test that the session
   environment still comes up.
