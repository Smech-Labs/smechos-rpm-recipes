Name:           smechos-rpm-macros
Version:        1
Release:        1
Summary:        RPM macros that set the SmechOS dist tag
License:        MIT
URL:            https://github.com/Smech-Labs/smechos-rpm-recipes
BuildArch:      noarch
Source0:        macros.zz-smechos

%description
Overrides %%dist so that packages built in a Fedora buildroot (for example on Copr)
get the SmechOS dist tag .smech1 in their release. The file name sorts after
Fedora's macros.dist, so this definition wins. It does not replace fedora-release
and can sit in a Stage 0 build root next to it. SmechOS itself ships the same
definition in smechos-release.

%prep

%build

%install
install -Dpm0644 %{SOURCE0} %{buildroot}%{_rpmmacrodir}/macros.zz-smechos

%files
%{_rpmmacrodir}/macros.zz-smechos

%changelog
* Fri Dec 18 2026 Smech <smech@smech.xyz> - 1-1
- Initial package
