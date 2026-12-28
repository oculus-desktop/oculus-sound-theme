
%global debug_package %{nil}
Name:           oculus-sound-theme
Version:        27.0
Release:        %autorelease -b 4
Summary:        Event sounds of Oculus Desktop
License:        Unlicense
URL:            https://github.com/oculus-desktop/oculus-sound-theme
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git

%description
The sounds Oculus Desktop plays for notifications and other events.

It originated at elementary OS (https://github.com/elementary/sound-theme) and
is now maintained by Oculus Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

# No %%check: the repository holds sounds and has no tests

%files
%license LICENSE
%{_datadir}/sounds/elementary/

%changelog
%autochangelog
