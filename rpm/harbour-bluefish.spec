# Jolla's Harbour store does not allow D-Bus service files: build that variant with
# "sfdk build -- --with harbour". Without the file, a notification can't start the app.
%bcond_with harbour

Name:       harbour-bluefish
Summary:    Cliente no oficial de Bluesky para Sailfish OS
Version:    0.1.1
Release:    1
License:    GPLv3
URL:        https://github.com/Jabato01/harbour-bluefish
Source0:    %{name}-%{version}.tar.bz2
Requires:   sailfishsilica-qt5 >= 0.10.9
BuildRequires:  pkgconfig(sailfishapp) >= 1.0.2
BuildRequires:  pkgconfig(Qt5Core)
BuildRequires:  pkgconfig(Qt5Qml)
BuildRequires:  pkgconfig(Qt5Quick)
BuildRequires:  pkgconfig(Qt5Network)
BuildRequires:  desktop-file-utils

%description
Cliente no oficial de Bluesky (AT Protocol) para Sailfish OS.
Proyecto personal sin vinculación con Bluesky Social PBC.

# This description section includes metadata for SailfishOS:Chum, see
# https://github.com/sailfishos-chum/main/blob/main/Metadata.md
%if 0%{?_chum}
Title: Bluefish
Type: desktop-application
DeveloperName: Jabato
Categories:
 - Network
 - Chat
Custom:
  Repo: https://github.com/Jabato01/harbour-bluefish
PackageIcon: https://raw.githubusercontent.com/Jabato01/harbour-bluefish/main/icons/harbour-bluefish.svg
AIRating: V
AINote: Vibe-coded with Claude Code; the author directed and tested it on a real phone
Links:
  Homepage: https://github.com/Jabato01/harbour-bluefish
  Bugtracker: https://github.com/Jabato01/harbour-bluefish/issues
%endif

%prep
%setup -q -n %{name}-%{version}

%build
%qmake5 %{?with_harbour:CONFIG+=harbour}
%make_build

%install
%qmake5_install

desktop-file-install --delete-original \
  --dir %{buildroot}%{_datadir}/applications \
   %{buildroot}%{_datadir}/applications/*.desktop

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%if %{without harbour}
%{_datadir}/dbus-1/services/org.jabato.bluefish.service
%endif

%changelog
* Sun Dec 06 2026 Jabato <125397292+Jabato01@users.noreply.github.com> - 0.1.1-1
- No app changes. Package metadata for SailfishOS:Chum.

* Sat Nov 14 2026 Jabato <125397292+Jabato01@users.noreply.github.com> - 0.1.0-1
- First release as Bluefish: timeline, feeds and lists, threads, profiles, search, posting,
  direct messages and native notifications.
