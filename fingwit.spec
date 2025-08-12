%global debug_package %{nil}

Name:		fingwit
Version:	1.0.1
Release:	1
Source0:	https://github.com/xapp-project/fingwit/archive/%{version}/%{name}-%{version}.tar.gz
Summary:	Fingerprint Configuration Tool
URL:		https://github.com/xapp-project/fingwit
License:	GPL-3.0
Group:		System/Tools

BuildSystem:	meson

BuildRequires:  gettext

%description
Fingwit is used to configure fingerprint authentication.
It's an XApp so it can work in any distribution and many desktop environments

%prep
%autosetup -p1

%files
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/fingwit.desktop
%{_datadir}/glib-2.0/schemas/org.x.fingwit.gschema.xml
%{_iconsdir}/hicolor/scalable/apps/fingwit*
%{_datadir}/locale/fr/LC_MESSAGES/fingwit.mo
