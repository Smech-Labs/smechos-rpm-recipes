# SmechOS release files: identity (os-release), release strings and the distribution macros.
# Replaces fedora-release, fedora-release-common and fedora-release-identity-*.
%global fedora_compat 46
%{!?build_id:%global build_id %(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%%s)}" +%%Y%%m%%d)}

Name:           smechos-release
Version:        1
Release:        0.1%{?dist}
Summary:        SmechOS release files
License:        MIT
URL:            https://github.com/Smech-Labs/smechos-docs
BuildArch:      noarch

Provides:       system-release = %{version}-%{release}
Provides:       system-release(releasever) = rolling
Provides:       system-release-cpe = %{version}-%{release}
# Compatibility: software and packages written for Fedora ask for these by name.
Provides:       fedora-release = %{fedora_compat}
Provides:       fedora-release-common = %{fedora_compat}
Provides:       fedora-release-identity-basic = %{fedora_compat}

%description
Identity files for SmechOS: /etc/os-release, the release strings, /etc/issue and the distribution macros
(%%dist is .smech1; %%fedora stays at the Rawhide number so that conditionals in recipes keep working).
There is no artwork and no variant: SmechOS is vanilla.

%install
install -d %{buildroot}%{_prefix}/lib %{buildroot}%{_sysconfdir} %{buildroot}%{_rpmconfigdir}/macros.d
cat > %{buildroot}%{_prefix}/lib/os-release <<'OSREL'
NAME="SmechOS"
PRETTY_NAME="SmechOS"
ID=smechos
ID_LIKE="fedora"
VERSION_ID=rolling
BUILD_ID=%{build_id}
CPE_NAME="cpe:/o:smechlabs:smechos"
SMECHOS_BASE_FEDORA=rawhide
DOCUMENTATION_URL="https://github.com/Smech-Labs/smechos-docs"
OSREL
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

%changelog
* Fri Dec 18 2026 Smech <smech@smech.xyz> - 1-0.1
- First draft: os-release, release strings, issue and the distribution macros
