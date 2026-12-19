Name:           smechos-fastfetch
Version:        1
Release:        1%{?dist}
Summary:        SmechOS fastfetch configuration and logo
License:        MIT
URL:            https://github.com/Smech-Labs/smechos-rpm-recipes
BuildArch:      noarch
Source0:        config.jsonc
Source1:        smechos-logo.txt
Requires:       fastfetch

%description
The original SmechOS fastfetch setup: the system-wide configuration and the SmechOS
logo, installed in /etc/xdg/fastfetch so that `fastfetch` shows SmechOS by default.

%prep

%build

%install
install -Dpm0644 %{SOURCE0} %{buildroot}%{_sysconfdir}/xdg/fastfetch/config.jsonc
install -Dpm0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/xdg/fastfetch/smechos-logo.txt

%files
%config(noreplace) %{_sysconfdir}/xdg/fastfetch/config.jsonc
%{_sysconfdir}/xdg/fastfetch/smechos-logo.txt

%changelog
* Fri Dec 18 2026 Smech <smech@smech.xyz> - 1-1
- Initial package, from the SmechOS RC4 files
