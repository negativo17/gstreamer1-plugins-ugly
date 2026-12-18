%global         majorminor 1.0

Name:           gstreamer1-plugins-ugly
Version:        1.28.10
Release:        1%{?dist}
Epoch:          1
Summary:        GStreamer streaming media framework "ugly" plugins
License:        LGPLv2+ and LGPLv2
URL:            http://gstreamer.freedesktop.org/

Source0:        http://gstreamer.freedesktop.org/src/gst-plugins-ugly/gst-plugins-ugly-%{version}.tar.xz

BuildRequires:  gstreamer1-devel >= %{version}
BuildRequires:  gstreamer1-plugins-base-devel >= %{version}

BuildRequires:  a52dec-devel >= 0.7.3
BuildRequires:  gcc-c++
BuildRequires:  gettext-devel >= 0.17
BuildRequires:  libdvdread-devel
BuildRequires:  libid3tag-devel >= 0.15.0
BuildRequires:  meson >= 0.48.0
BuildRequires:  orc-devel >= 0.4.16
BuildRequires:  pkgconfig(gmodule-no-export-2.0)
BuildRequires:  pkgconfig(libcdio) >= 0.76
BuildRequires:  pkgconfig(libmpeg2) >= 0.5.1
BuildRequires:  pkgconfig(mad) >= 0.15
BuildRequires:  pkgconfig(x264) >= 0.120

Obsoletes:      %{name}-free < %{?epoch}:%{version}-%{release}
Provides:       %{name}-free = %{?epoch}:%{version}-%{release}
Provides:       %{name}-free%{?_isa} = %{?epoch}:%{version}-%{release}

%description
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This module contains a set of plugins that have good quality and correct
functionality, but distributing them might pose problems. The license on either
the plugins or the supporting libraries might not be how we'd like. The code
might be widely known to present patent problems. Distributors should check if
they want/can ship these plugins.

%prep
%autosetup -n gst-plugins-ugly-%{version}

%build
%meson \
  -D package-name="Fedora GStreamer-plugins-ugly package" \
  -D package-origin="https://negativo17.org" \
  -D a52dec=enabled \
  -D asfdemux=enabled \
  -D cdio=enabled \
  -D doc=disabled \
  -D dvdlpcmdec=enabled \
  -D dvdread=enabled \
  -D dvdsub=enabled \
  -D gpl=enabled \
  -D mpeg2dec=enabled \
  -D realmedia=enabled \
  -D sidplay=disabled \
  -D x264=enabled \
  -D x264_libraries=libx264_main10.so

%meson_build

%install
%meson_install
find %{buildroot} -name '*.la' -delete
%find_lang gst-plugins-ugly-%{majorminor}

%files -f gst-plugins-ugly-%{majorminor}.lang
%license COPYING
%doc ChangeLog MAINTAINERS README.md release-notes-1.28.md
%{_datadir}/gstreamer-%{majorminor}/presets/*.prs
%{_libdir}/gstreamer-%{majorminor}/libgstasf.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdlpcmdec.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdsub.so
%{_libdir}/gstreamer-%{majorminor}/libgsta52dec.so
%{_libdir}/gstreamer-%{majorminor}/libgstcdio.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdread.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpeg2dec.so
%{_libdir}/gstreamer-%{majorminor}/libgstrealmedia.so
%{_libdir}/gstreamer-%{majorminor}/libgstx264.so

%changelog
* Fri Dec 18 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.10-1
- Update to 1.28.10.

* Sun Nov 08 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.9-1
- Update to 1.28.9.

* Mon Oct 12 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.8-1
- Update to 1.28.8.

* Thu Sep 17 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.7-1
- Update to 1.28.7.

* Sun Aug 09 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.6-1
- Update to 1.28.6.

* Wed Jul 15 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.5-1
- Update to 1.28.5.

* Tue Jun 16 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.4-1
- Update to 1.28.4.

* Mon May 18 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.3-1
- Update to 1.28.3.

* Mon Apr 20 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.2-1
- Update to 1.28.2.

* Mon Mar 09 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.1-1
- Update to 1.28.1.

* Mon Feb 16 2026 Simone Caronni <negativo17@gmail.com> - 1:1.28.0-1
- Update to 1.28.0.
- Trim changelog.

* Fri Jan 09 2026 Simone Caronni <negativo17@gmail.com> - 1:1.26.10-1
- Update to 1.26.10.

* Wed Dec 17 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.9-1
- Update to 1.26.9.

* Fri Nov 21 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.8-1
- Update to 1.26.8.

* Mon Oct 20 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.7-1
- Update to 1.26.7.

* Wed Sep 17 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.6-1
- Update to 1.26.6.

* Sun Aug 24 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.5-1
- Update to 1.26.5.

* Sat Jun 28 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.3-1
- Update to 1.26.3.

* Mon Jun 09 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.2-1
- Update to 1.26.2.

* Sun Apr 27 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.1-1
- Update to 1.26.1.

* Sat Mar 29 2025 Simone Caronni <negativo17@gmail.com> - 1:1.26.0-1
- Update to 1.26.0.
- Trim changelog.

* Sat Jan 11 2025 Simone Caronni <negativo17@gmail.com> - 1:1.24.11-1
- Update to 1.24.11.
