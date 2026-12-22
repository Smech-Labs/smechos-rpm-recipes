# SmechOS release files: identity (os-release), release strings and the distribution macros.
# Replaces fedora-release, fedora-release-common and fedora-release-identity-*.
%global fedora_compat 46
# The release package comes in three flavors (Smech, 2026-12-19), selected with --define "flavor <name>":
#   rolling   (default)  PRETTY_NAME "SmechOS Rolling", VERSION_ID=rolling, no BUILD_ID field: the moving branch
#   testing              PRETTY_NAME "SmechOS Testing Branch", VERSION_ID=rolling, no BUILD_ID field: rolling-testing
#   snappy               PRETTY_NAME "SmechOS Snappy <date>", BUILD_ID=<date> and VERSION_ID=<date>: one snapshot;
#                        needs --define "build_date YYYYMMDD"
# The flavor is part of the release, so each repository carries its own build and a snapshot sorts above earlier ones.
# Two SmechOS fields: SMECH_CHANNEL (rolling, rolling-testing or snappy) is in every flavor; SMECH_BUILD_ID, the build date
# and time in UTC (YYYYMMDDTHHMMSSZ), is ONLY on snappy (Smech, 2026-12-19). A snapshot build takes the time from the clock or the
# pipeline pins it with --define "smech_build_id 20261219T143005Z" (its date must be the snapshot date).
%{!?flavor:%global flavor rolling}
%if "%{flavor}" == "snappy"
%{!?build_date:%{error:the snappy flavor needs --define "build_date YYYYMMDD"}}
%{!?smech_build_id:%global smech_build_id %(date -u +%%Y%%m%%dT%%H%%M%%SZ)}
%global pretty_name SmechOS Snappy %{build_date}
%global smech_channel snappy
%global smech_build_id_line SMECH_BUILD_ID=%{smech_build_id}
%global build_id_line BUILD_ID=%{build_date}
%global version_id %{build_date}
%global flavor_tag snappy.%{build_date}
%global flavor_rank 1
%else
%if "%{flavor}" == "testing"
%global pretty_name SmechOS Testing Branch
%global smech_channel rolling-testing
%global flavor_rank 3
%else
%global pretty_name SmechOS Rolling
%global smech_channel rolling
%global flavor_rank 2
%endif
%global build_id_line %{nil}
%global smech_build_id_line %{nil}
%global version_id rolling
%global flavor_tag %{flavor}
%endif

Name:           smechos-release
Version:        1
Release:        0.11.%{flavor_rank}.%{flavor_tag}%{?dist}
Summary:        SmechOS release files
License:        MIT
URL:            https://github.com/Smech-Labs/smechos-rpm-recipes
BuildArch:      noarch
Source1:        smechos.repo
Source2:        RPM-GPG-KEY-smechos
Source3:        os-release

Provides:       system-release = %{version}-%{release}
Provides:       system-release(releasever) = rolling
# Fedora packages can require the numbered base independently of DNF's releasever.
Provides:       system-release(%{fedora_compat})
Provides:       system-release-cpe = %{version}-%{release}
# Compatibility: software and packages written for Fedora ask for these by name.
Provides:       fedora-release = %{fedora_compat}
Provides:       fedora-release-common = %{fedora_compat}
Provides:       fedora-release-identity-basic = %{fedora_compat}

# Replace Fedora release and identity packages up to our supported Fedora base.
%global fedora_release_ceiling %{lua:print(tonumber(rpm.expand("%{fedora_compat}")) + 1)}
Obsoletes:      fedora-release < %{fedora_release_ceiling}
Obsoletes:      fedora-release-budgie < %{fedora_release_ceiling}
Obsoletes:      fedora-release-budgie-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-cinnamon < %{fedora_release_ceiling}
Obsoletes:      fedora-release-cloud < %{fedora_release_ceiling}
Obsoletes:      fedora-release-common < %{fedora_release_ceiling}
Obsoletes:      fedora-release-compneuro < %{fedora_release_ceiling}
Obsoletes:      fedora-release-container < %{fedora_release_ceiling}
Obsoletes:      fedora-release-coreos < %{fedora_release_ceiling}
Obsoletes:      fedora-release-cosmic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-cosmic-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-designsuite < %{fedora_release_ceiling}
Obsoletes:      fedora-release-flatpak < %{fedora_release_ceiling}
Obsoletes:      fedora-release-i3 < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-basic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-budgie < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-budgie-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-cinnamon < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-cloud < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-compneuro < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-container < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-coreos < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-cosmic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-cosmic-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-designsuite < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-flatpak < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-i3 < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-iot < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-kde-desktop < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-kde-mobile < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-kinoite < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-kinoite-mobile < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-lxde < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-lxqt < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-matecompiz < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-miraclewm < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-miraclewm-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-mobility < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-server < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-silverblue < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-snappy < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-soas < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-sway < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-sway-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-toolbx < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-workstation < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-wsl < %{fedora_release_ceiling}
Obsoletes:      fedora-release-identity-xfce < %{fedora_release_ceiling}
Obsoletes:      fedora-release-iot < %{fedora_release_ceiling}
Obsoletes:      fedora-release-kde-desktop < %{fedora_release_ceiling}
Obsoletes:      fedora-release-kde-mobile < %{fedora_release_ceiling}
Obsoletes:      fedora-release-kinoite < %{fedora_release_ceiling}
Obsoletes:      fedora-release-kinoite-mobile < %{fedora_release_ceiling}
Obsoletes:      fedora-release-lxde < %{fedora_release_ceiling}
Obsoletes:      fedora-release-lxqt < %{fedora_release_ceiling}
Obsoletes:      fedora-release-matecompiz < %{fedora_release_ceiling}
Obsoletes:      fedora-release-miraclewm < %{fedora_release_ceiling}
Obsoletes:      fedora-release-miraclewm-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-mobility < %{fedora_release_ceiling}
Obsoletes:      fedora-release-ostree-desktop < %{fedora_release_ceiling}
Obsoletes:      fedora-release-server < %{fedora_release_ceiling}
Obsoletes:      fedora-release-silverblue < %{fedora_release_ceiling}
Obsoletes:      fedora-release-snappy < %{fedora_release_ceiling}
Obsoletes:      fedora-release-soas < %{fedora_release_ceiling}
Obsoletes:      fedora-release-sway < %{fedora_release_ceiling}
Obsoletes:      fedora-release-sway-atomic < %{fedora_release_ceiling}
Obsoletes:      fedora-release-toolbx < %{fedora_release_ceiling}
Obsoletes:      fedora-release-workstation < %{fedora_release_ceiling}
Obsoletes:      fedora-release-wsl < %{fedora_release_ceiling}
Obsoletes:      fedora-release-xfce < %{fedora_release_ceiling}

# No SmechOS system pulls from Fedora (Smech, 2026-12-19): Fedora's repository definitions and keys are replaced, not shipped.
Obsoletes:      fedora-repos < %{fedora_release_ceiling}
Obsoletes:      fedora-repos-archive < %{fedora_release_ceiling}
Obsoletes:      fedora-repos-modular < %{fedora_release_ceiling}
Obsoletes:      fedora-repos-ostree < %{fedora_release_ceiling}
Obsoletes:      fedora-repos-rawhide < %{fedora_release_ceiling}
Obsoletes:      fedora-gpg-keys < %{fedora_release_ceiling}

%description
Identity files for SmechOS: /etc/os-release, the release strings, /etc/issue, the distribution macros and the
repository definitions (/etc/yum.repos.d/smechos.repo) with their signing key
(%%dist is .smech1; %%fedora stays at the Rawhide number so that conditionals in recipes keep working).
There is no artwork and no variant: SmechOS is vanilla.

%install
install -d %{buildroot}%{_prefix}/lib %{buildroot}%{_sysconfdir} %{buildroot}%{_rpmconfigdir}/macros.d
sed -e 's|@PRETTY_NAME@|%{pretty_name}|' -e 's|@VERSION_ID@|%{version_id}|' -e 's|@SMECH_CHANNEL@|%{smech_channel}|' -e 's|^@SMECH_BUILD_ID_LINE@$|%{smech_build_id_line}|' -e 's|^@BUILD_ID_LINE@$|%{build_id_line}|' -e '/^$/d' %{SOURCE3} > %{buildroot}%{_prefix}/lib/os-release
ln -s ../usr/lib/os-release %{buildroot}%{_sysconfdir}/os-release
echo "SmechOS rolling" > %{buildroot}%{_prefix}/lib/system-release
echo "cpe:/o:smechlabs:smechos" > %{buildroot}%{_prefix}/lib/system-release-cpe
ln -s ../usr/lib/system-release %{buildroot}%{_sysconfdir}/system-release
ln -s ../usr/lib/system-release %{buildroot}%{_sysconfdir}/smechos-release
ln -s ../usr/lib/system-release-cpe %{buildroot}%{_sysconfdir}/system-release-cpe
printf '\\S\nKernel \\r on \\m (\\l)\n\n' > %{buildroot}%{_sysconfdir}/issue
printf '\\S\nKernel \\r on \\m (\\l)\n\n' > %{buildroot}%{_sysconfdir}/issue.net
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.dist <<'MACROS'
# Distribution macros of SmechOS.
%%dist .smech1
%%smechos 1
%%fedora %{fedora_compat}
%%fc%{fedora_compat} 1
MACROS
install -Dpm0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/yum.repos.d/smechos.repo
install -Dpm0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/pki/rpm-gpg/RPM-GPG-KEY-smechos

%check
# os-release(5): the file is a shell-compatible list of NAME=value lines, so it must source cleanly, and the
# identifier fields use only lower case letters, digits and . _ -
f=%{buildroot}%{_prefix}/lib/os-release
! grep -n '@' "$f"
! grep -n -v -E '^(#.*|)$|^[A-Z][A-Z0-9_]*=' "$f"
( set -eu; . "$f"
  test -n "$NAME" && test -n "$PRETTY_NAME"
  printf '%s\n' "$ID" "$VERSION_ID" | grep -E -x '[a-z0-9._-]+'
  for i in $ID_LIKE; do printf '%s\n' "$i" | grep -E -x '[a-z0-9._-]+'; done
  # BUILD_ID exists only on a snappy snapshot, and then it is the date in PRETTY_NAME
  case '%{flavor}' in
    snappy) printf '%s\n' "$BUILD_ID" | grep -E -x '[0-9]{8}'; test "$PRETTY_NAME" = "SmechOS Snappy $BUILD_ID"; test "$VERSION_ID" = "$BUILD_ID" ;;
    *) test -z "${BUILD_ID:-}"; ! grep -q '^BUILD_ID' "$f"; test "$VERSION_ID" = rolling; test "$PRETTY_NAME" = '%{pretty_name}' ;;
  esac
  printf '%s\n' "$CPE_NAME" | grep -E -x 'cpe:/o:[^: ]+:[^: ]+'
  for u in "$HOME_URL" "$DOCUMENTATION_URL" "$BUG_REPORT_URL"; do printf '%s\n' "$u" | grep -E -x 'https://[^ ]+'; done
  test "$ID" = smechos && test "$NAME" = smechos
  # SMECH_CHANNEL is in every flavor; SMECH_BUILD_ID (date and time in UTC) only on snappy, and on the snapshot's date
  test "$SMECH_CHANNEL" = '%{smech_channel}'
  case '%{flavor}' in
    snappy) printf '%s\n' "$SMECH_BUILD_ID" | grep -E -x '[0-9]{8}T[0-9]{6}Z'; case "$SMECH_BUILD_ID" in "$BUILD_ID"T*) : ;; *) false ;; esac ;;
    *) test -z "${SMECH_BUILD_ID:-}"; ! grep -q '^SMECH_BUILD_ID' "$f" ;;
  esac
)

%files
%{_prefix}/lib/os-release
%{_sysconfdir}/os-release
%{_prefix}/lib/system-release
%{_prefix}/lib/system-release-cpe
%{_sysconfdir}/system-release
%{_sysconfdir}/smechos-release
%{_sysconfdir}/system-release-cpe
%config(noreplace) %{_sysconfdir}/issue
%config(noreplace) %{_sysconfdir}/issue.net
%{_rpmconfigdir}/macros.d/macros.dist
%config(noreplace) %{_sysconfdir}/yum.repos.d/smechos.repo
%{_sysconfdir}/pki/rpm-gpg/RPM-GPG-KEY-smechos

%changelog
* Sun Dec 20 2026 Smech <smech@smech.xyz> - 1-0.11
- Put a numeric flavor rank in the Release (1 snappy, 2 rolling, 3 testing) so the order does not depend on the flavor name:
  alphabetical order put a testing build above a rolling one and a snapshot above both. A snapshot is frozen and
  sorts lowest; the testing branch is ahead of rolling and sorts highest.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.10
- Rename the vendor field SMECHOS_BASE_FEDORA to SMECH_BASE_FEDORA, so all SmechOS fields share the SMECH_ prefix.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.9
- SMECH_BUILD_ID exists only on the snappy flavor (like BUILD_ID); the moving branches do not get it. SMECH_CHANNEL
  stays in every flavor.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.8
- Add SMECH_CHANNEL (rolling, rolling-testing or snappy) and SMECH_BUILD_ID (build date and time in UTC,
  YYYYMMDDTHHMMSSZ) to os-release in every flavor.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.7
- NAME is smechos. On a snappy snapshot VERSION_ID is the snapshot date, the same as BUILD_ID; the moving branches
  have VERSION_ID=rolling and no BUILD_ID field at all.
- Add DEFAULT_HOSTNAME and the blue ANSI_COLOR of the design; BUG_REPORT_URL is the Smech Labs issue tracker.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.6
- Build per flavor: rolling (PRETTY_NAME "SmechOS Rolling"), testing ("SmechOS Testing Branch") and snappy
  ("SmechOS Snappy <date>" with BUILD_ID=<date>). No BUILD_ID on the moving branches.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.5
- Write os-release as os-release(5) asks: URLs (home, documentation, bugs), ANSI_COLOR, ID_LIKE as a list, and
  BUILD_ID=rolling (a snapshot build passes the date). Check the file in %%check.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.4
- Obsolete fedora-repos* and fedora-gpg-keys: no SmechOS system pulls from Fedora's repositories.

* Sat Dec 19 2026 Smech <smech@smech.xyz> - 1-0.3
- Ship /etc/yum.repos.d/smechos.repo (rolling enabled, rolling-testing disabled) and the repository signing key
  (the development key for now; the production key replaces it).

* Fri Dec 18 2026 Smech <smech@smech.xyz> - 1-0.2
- Obsolete Fedora release and identity packages through Fedora 46.
- Point the RPM URL at the recipe repository and omit the documentation URL.

* Fri Dec 18 2026 Smech <smech@smech.xyz> - 1-0.1
- First draft: os-release, release strings, issue and the distribution macros
