# The new wow64 mode is disabled by default
# https://gitlab.winehq.org/wine/wine/-/releases/wine-9.0#wow64
%if 0%{?fedora} >= 43
%bcond new_wow64 1
%else
%bcond new_wow64 0
%endif

# Full commit and short commit reference for wine-git
%global tag 11.23
%global bumpver 2

%global commit 23d161d8c6b7b26ffa23666956bace3adc677976
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global staging_commit 790f9f23a07af3611cff8f7fb7d2356c3379e6af
%{?staging_commit:%global staging_shortcommit %(c=%{staging_commit}; echo ${c:0:7})}


# Compiling the preloader fails with hardening enabled
%undefine _hardened_build

%global no64bit   0
%global winegecko 2.47.4
%global winemono  11.3.0
%if 0%{?fedora}
%global opencl    1
%endif
#global _default_patch_fuzz 2
%ifarch %{ix86}
%global winepedir i386-windows
%global winepedirs %{winepedir}
%global winesodir i386-unix
%endif
%ifarch x86_64
%global winepedir x86_64-windows
%if %{with new_wow64}
%global winepedirs %["{i386-windows,%{winepedir}}"]
%else
%global winepedirs %{winepedir}
%endif
%global winesodir x86_64-unix
%endif
%ifarch aarch64
%global winepedir aarch64-windows
%if %{with new_wow64}
%global winepedirs %["{i386-windows,%{winepedir}}"]
%else
%global winepedirs %{winepedir}
%endif
%global winesodir aarch64-unix
%global __brp_llvm_compile_lto_elf %nil
%global __brp_strip_lto %nil
%global __brp_strip_static_archive %nil
%endif

# build with wine-staging patches, see:  https://github.com/wine-staging/wine-staging
%if 0%{?fedora} || 0%{?rhel}
%global wine_staging 1
%endif
# 0%%{?fedora}

Name:           wine-git
Version:        %{tag}^%{bumpver}.git.%{shortcommit}
Release:        ec.%autorelease -b 40
Summary:        A compatibility layer for windows applications

Conflicts:      wine
Provides:       wine = %{version}-%{release}

License:        LGPL-2.1-or-later
URL:            https://www.winehq.org/
Source0:        https://gitlab.winehq.org/wine/wine/-/archive/%{shortcommit}/wine-%{shortcommit}.tar.gz

Source1:        wine.systemd
Source2:        wine-README-Fedora

# desktop files
Source100:      wine-notepad.desktop
Source101:      wine-regedit.desktop
Source102:      wine-uninstaller.desktop
Source103:      wine-winecfg.desktop
Source104:      wine-winefile.desktop
Source105:      wine-winemine.desktop
Source106:      wine-winhelp.desktop
Source107:      wine-wineboot.desktop
Source108:      wine-wordpad.desktop
Source109:      wine-oleview.desktop

# AppData files
Source150:      wine.appdata.xml

# wine bugs

# desktop dir
Source200:      wine.menu
Source201:      wine.directory

# mime types
Source300:      wine-mime-msi.desktop

# kernel module ntsync
Source400:      wine-ntsync.conf

# smooth tahoma (#693180)
# disable embedded bitmaps
Source501:      wine-tahoma.conf
# and provide a readme
Source502:      wine-README-tahoma

Patch511:       wine-cjk.patch

%ifarch aarch64
Patch600:       2026_08_17_bylaws_rebased.patch
Patch602:       2026_08_30-arm64ec-fex-bootstrap-order.patch
Patch603:       2026_09_15-msvcrt-idempotent-cxx-unregister.patch
Patch604:       2026_09_15-uxtheme-clip-parent-background.patch
Patch605:       2026_09_15-winewayland-popup-subsurfaces.patch
Patch606:       2026_09_15-d2d1-layers-primitive-blend.patch
Patch607:       2026_09_15-win32u-unclamped-window-sizes.patch
Patch608:       2026_09_16-win32u-protect-paint-dc.patch
Patch609:       2026_09_16-winewayland-follow-host-color-scheme.patch
Patch610:       2026_09_16-win32u-monitor-physical-position.patch
Patch611:       2026_09_16-comctl32-groupbox-caption-row.patch
Patch612:       2026_09_16-win32u-vulkan-swapchain-pnext.patch
Patch613:       2026_09_16-winewayland-primary-output.patch
Patch614:       2026_09_17-winewayland-decorations-default.patch
Patch615:       2026_09_17-d2d1-collinear-outline-join.patch
Patch616:       2026_09_17-winewayland-tiled-fixed-size.patch
Patch617:       2026_09_17-winewayland-follow-output.patch
Patch618:       2026_09_17-win32u-extend-virtual-modes.patch
Patch619:       2026_09_17-vkd3d-shader-state-block-keywords.patch
Patch621:       2026_09_26-ntdll-subpage-guard-decommit.patch
Patch622:       2026_09_26-ntdll-unaligned-shared-sections.patch
Patch623:       2026_10_04-dsound-3d-input-tail.patch
Patch624:       2026_10_04-winewayland-stale-client-surfaces.patch
Patch625:       2026_10_04-mfreadwrite-pass-dxgi-samples.patch
Patch626:       2026_10_05-ntdll-thread-stack-guard-headroom.patch
Patch627:       2026_10_05-ntdll-arm64ec-bounds-check-RtlIsEcCode.patch
Patch628:       2026_10_05-msvcrt-mark-rethrow-in-filter.patch
Patch629:       2026_10_05-winewayland-fractional-scale-lock-order.patch
Patch630:       2026_10_05-winewayland-trackpad-smooth-scroll.patch
Patch631:       2026_10_06-winewayland-protocols.patch
Patch632:       2026_10_06-win32u-menu-keyboard-cues.patch
Patch633:       2026_10_06-winewayland-xdg-parent.patch
Patch634:       2026_10_06-win32u-winewayland-dead-keys.patch
Patch635:       2026_10_06-secur32-ntoskrnl-eager-rpcrt4.patch
Patch636:       2026_10_06-win32u-mat2-negative-fixed.patch
Patch637:       2026_10_06-kernelbase-lightroom-cef-in-process-gpu.patch
Patch638:       2026_10_06-win32u-popup-owner-hint.patch
Patch639:       2026_10_06-winewayland-xdg-decoration.patch
Patch640:       2026_10_06-win32u-scrollbar-orientation.patch
Patch641:       2026_10_07-win32u-menu-escape.patch
Patch642:       2026_10_07-mshtml-docopen-navcomplete.patch
Patch643:       2026_10_07-comctl32-datetime-field-width.patch
Patch644:       2026_10_07-winewayland-owned-fullscreen-popups.patch
Patch645:       2026_10_07-win32u-sdr-white-level.patch
Patch646:       2026_10_07-win32u-keep-layered-surface.patch
Patch647:       2026_10_08-explorer-desktop-foreground.patch
Patch648:       2026_10_10-mshtml-zoom-dpi.patch
Patch649:       2026_10_10-msvcrt-utf8-locale-name.patch
Patch651:       2026_10_10-opengl32-ext-dsa-procs.patch
Patch652:       2026_10_10-winewayland-fullscreen-output-origin.patch
Patch653:       2026_10_11-msvcrt-scanf-no-d-exponent.patch
Patch654:       2026_10_11-msvcp-money-facet-ids.patch
Patch655:       2026_10_13-ntdll-skip-autofs-mounts.patch
Patch656:       2026_11_08-kernel32-unregister-app-recovery-callback.patch
Patch657:       2026_11_09-winebth-paired-devices-only.patch
Patch658:       2026_11_15-winewayland-icon-buffer-lifetime.patch
Patch659:       2026_11_15-dbghelp-pdb-defrange-gap-null-func.patch
Patch660:       2026_11_15-ntdll-acpi-firmware-tables.patch
Patch661:       2026_11_19-icu-nls-known-locales.patch
Patch662:       2026_11_23-winewayland-hide-detached-client-surface.patch
%endif

%if 0%{?wine_staging}
# wine-staging patches
# pulseaudio-patch is covered by that patch-set, too.
Source900:        https://gitlab.winehq.org/wine/wine-staging/-/archive/%{staging_shortcommit}/wine-staging-%{staging_shortcommit}.tar.gz
%endif

%if !%{?no64bit}
# Fedora 36 Clang doesn't build PE binaries on ARM at the moment
# Wine 9.15 and higher requires ARM MinGW binaries (dlltool)
ExclusiveArch:  %{ix86} x86_64 aarch64
%else
ExclusiveArch:  %{ix86}
%endif

BuildRequires:  bison
BuildRequires:  flex
%ifarch aarch64
BuildRequires:  clang >= 5.0
BuildRequires:  lld
BuildRequires:  llvm-devel
%else
BuildRequires:  gcc
%endif
BuildRequires:  autoconf
BuildRequires:  make
BuildRequires:  desktop-file-utils
BuildRequires:  alsa-lib-devel
BuildRequires:  audiofile-devel
BuildRequires:  freeglut-devel
BuildRequires:  libieee1284-devel
%if 0%{?fedora} >= 45
BuildRequires:  git-core
%endif

BuildRequires:  librsvg2
BuildRequires:  librsvg2-devel
BuildRequires:  libstdc++-devel
BuildRequires:  pkgconfig(libusb-1.0)
%if 0%{?opencl}
BuildRequires:  ocl-icd-devel
BuildRequires:  opencl-headers
%endif
BuildRequires:  openldap-devel
BuildRequires:  perl-generators
BuildRequires:  unixODBC-devel
BuildRequires:  sane-backends-devel
BuildRequires:  systemd-devel
BuildRequires:  fontforge freetype-devel
BuildRequires:  libgphoto2-devel
BuildRequires:  libpcap-devel
# modular x
BuildRequires:  libX11-devel
BuildRequires:  mesa-libGL-devel mesa-libGLU-devel
BuildRequires:  libXxf86dga-devel libXxf86vm-devel
BuildRequires:  libXrandr-devel libXrender-devel
BuildRequires:  libXext-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXcomposite-devel
BuildRequires:  fontconfig-devel
BuildRequires:  giflib-devel
BuildRequires:  cups-devel
BuildRequires:  libXmu-devel
BuildRequires:  libXi-devel
BuildRequires:  libXcursor-devel
BuildRequires:  dbus-devel
BuildRequires:  gnutls-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  gsm-devel
BuildRequires:  libv4l-devel
BuildRequires:  fontpackages-devel
BuildRequires:  gettext-devel
BuildRequires:  chrpath
BuildRequires:  gstreamer1-devel
BuildRequires:  gstreamer1-plugins-base-devel
%if 0%{?fedora} || 0%{?rhel} >= 9
BuildRequires:  mpg123-devel
%endif
BuildRequires:  SDL2-devel
BuildRequires:  vulkan-devel
BuildRequires:  libappstream-glib
BuildRequires:  pcsc-lite-devel

# Silverlight DRM-stuff needs XATTR enabled.
%if 0%{?wine_staging}
BuildRequires:  gtk3-devel
BuildRequires:  libattr-devel
BuildRequires:  libva-devel
%endif
# 0%%{?wine_staging}

BuildRequires:  icoutils

%ifarch %{ix86} x86_64
BuildRequires:  mingw32-FAudio
BuildRequires:  mingw64-FAudio
BuildRequires:  mingw32-gcc
BuildRequires:  mingw64-gcc
BuildRequires:  mingw32-lcms2
BuildRequires:  mingw64-lcms2
BuildRequires:  mingw32-libpng
BuildRequires:  mingw64-libpng
BuildRequires:  mingw32-libtiff
BuildRequires:  mingw64-libtiff
BuildRequires:  mingw32-libxml2
BuildRequires:  mingw64-libxml2
BuildRequires:  mingw32-libxslt
BuildRequires:  mingw64-libxslt
BuildRequires:  mingw32-vkd3d >= 1.14
BuildRequires:  mingw64-vkd3d >= 1.14
BuildRequires:  mingw32-vulkan-headers
BuildRequires:  mingw64-vulkan-headers
BuildRequires:  mingw32-zlib
BuildRequires:  mingw64-zlib
%endif

Requires:       wine-common = %{version}-%{release}
Requires:       wine-desktop = %{version}-%{release}
#Requires:       ntsync-autoload = %{version}-%{release}
Requires:       wine-winefonts = %{version}-%{release}

# x86-32 parts
%ifarch %{ix86} x86_64
%if 0%{?fedora}
%if %[ !( "x86_64" == "%{_target_cpu}" && %{with new_wow64} ) ]
Requires:       wine-core(x86-32) = %{version}-%{release}
Requires:       wine-cms(x86-32) = %{version}-%{release}
Requires:       wine-ldap(x86-32) = %{version}-%{release}
Requires:       wine-smartcard(x86-32) = %{version}-%{release}
Requires:       wine-twain(x86-32) = %{version}-%{release}
Requires:       wine-pulseaudio(x86-32) = %{version}-%{release}
Requires:       wine-opencl(x86-32) = %{version}-%{release}
Requires:       mesa-dri-drivers(x86-32)
Recommends:     wine-dxvk(x86-32)
Recommends:     gstreamer1-plugins-good(x86-32)
%endif
%endif
Requires:       mingw32-wine-gecko = %winegecko
Requires:       wine-mono = %winemono
#  wait for rhbz#968860 to require arch-specific samba-winbind-clients
Requires:       /usr/bin/ntlm_auth
Recommends:     dosbox-staging
%endif

# x86-64 parts
%ifarch x86_64
Requires:       wine-core(x86-64) = %{version}-%{release}
Requires:       wine-cms(x86-64) = %{version}-%{release}
Requires:       wine-ldap(x86-64) = %{version}-%{release}
Requires:       wine-smartcard(x86-64) = %{version}-%{release}
Requires:       wine-twain(x86-64) = %{version}-%{release}
Requires:       wine-pulseaudio(x86-64) = %{version}-%{release}
%if 0%{?fedora}
Requires:       wine-opencl(x86-64) = %{version}-%{release}
Requires:       mingw64-wine-gecko = %winegecko
Requires:       wine-mono = %winemono
Recommends:     wine-dxvk(x86-64)
Recommends:     dosbox-staging
%endif
Requires:       mesa-dri-drivers(x86-64)
Recommends:     gstreamer1-plugins-good(x86-64)
%endif

# aarch64 parts
%ifarch aarch64
Requires:       wine-core(aarch-64) = %{version}-%{release}
Requires:       wine-cms(aarch-64) = %{version}-%{release}
Requires:       wine-ldap(aarch-64) = %{version}-%{release}
Requires:       wine-smartcard(aarch-64) = %{version}-%{release}
Requires:       wine-twain(aarch-64) = %{version}-%{release}
Requires:       wine-pulseaudio(aarch-64) = %{version}-%{release}
Requires:       wine-opencl(aarch-64) = %{version}-%{release}
Requires:       mingw64-wine-gecko = %winegecko
Requires:       mesa-dri-drivers(aarch-64)
Requires:       mingw32-wine-gecko = %winegecko
Requires:       ntsync-autoload = %{version}-%{release}
Requires:       fex-emu-wine
Requires:       wine-dxvk
Requires:       wine-dxvk-d3d8
Requires:       wine-dxvk-d3d9
Requires:       wine-dxvk-d3d10
Requires:       wine-vkd3d-proton
Requires:       wine-d7vk
Requires:       wine-mono = %winemono
%endif

%description
Wine as a compatibility layer for UNIX to run Windows applications. This
package includes a program loader, which allows unmodified Windows
3.x/9x/NT binaries to run on x86 and x86_64 Unixes. Wine can use native system
.dll files if they are available.

In Fedora wine is a meta-package which will install everything needed for wine
to work smoothly. Smaller setups can be achieved by installing some of the
wine-* sub packages.

%package core
Summary:        Wine core package
Requires(postun): /sbin/ldconfig
Requires(posttrans):   %{_sbindir}/alternatives
Requires(preun):       %{_sbindir}/alternatives

# require -filesystem
Requires:       wine-filesystem = %{version}-%{release}
%if %{with new_wow64}
Provides:       wine-core(wow64-libdir)
%endif

Conflicts:     wine-core
Provides:      wine-core%{?_isa} = %{version}-%{release}
Provides:      wine-core = %{version}-%{release}

%ifarch %{ix86}
# CUPS support uses dlopen - rhbz#1367537
Requires:       cups-libs(x86-32)
Requires:       freetype(x86-32)
Requires:       (nss-mdns(x86-32) if nss-mdns(x86-64))
Requires:       gnutls(x86-32)
Requires:       libXcomposite(x86-32)
Requires:       libXcursor(x86-32)
Requires:       libXinerama(x86-32)
Requires:       libXrandr(x86-32)
Requires:       libXrender(x86-32)
#dlopen in windowscodesc (fixes rhbz#1085075)
Requires:       libpng(x86-32)
Requires:       libpcap(x86-32)
Requires:       libv4l(x86-32)
Requires:       unixODBC(x86-32)
Requires:       SDL2(x86-32)
Requires:       vulkan-loader(x86-32)
%if 0%{?wine_staging}
Requires:       libva(x86-32)
%endif
Requires:  mingw32-FAudio
Requires:  mingw32-lcms2
Requires:  mingw32-libjpeg-turbo
Requires:  mingw32-libpng
Requires:  mingw32-libtiff
Requires:  mingw32-libxml2
Requires:  mingw32-libxslt
Requires:  mingw32-vkd3d >= 1.14
Requires:  mingw32-win-iconv
Requires:  mingw32-zlib
Provides:  wine-wow32 = %{version}-%{release}
Obsoletes: wine-wow32 < 10.4-6
%endif

%ifarch x86_64
# CUPS support uses dlopen - rhbz#1367537
Requires:       cups-libs(x86-64)
Requires:       freetype(x86-64)
Requires:       (nss-mdns(x86-64) if nss-mdns(x86-32))
Requires:       gnutls(x86-64)
Requires:       libXcomposite(x86-64)
Requires:       libXcursor(x86-64)
Requires:       libXinerama(x86-64)
Requires:       libXrandr(x86-64)
Requires:       libXrender(x86-64)
#dlopen in windowscodesc (fixes rhbz#1085075)
Requires:       libpng(x86-64)
Requires:       libpcap(x86-64)
Requires:       libv4l(x86-64)
Requires:       unixODBC(x86-64)
Requires:       SDL2(x86-64)
Requires:       vulkan-loader(x86-64)
%if 0%{?wine_staging}
Requires:       libva(x86-64)
%endif
Requires:  mingw64-FAudio
Requires:  mingw64-lcms2
Requires:  mingw64-libjpeg-turbo
Requires:  mingw64-libpng
Requires:  mingw64-libtiff
Requires:  mingw64-libxml2
Requires:  mingw64-libxslt
Requires:  mingw64-vkd3d >= 1.14
Requires:  mingw64-win-iconv
Requires:  mingw64-zlib
Provides:  wine-wow64 = %{version}-%{release}
Obsoletes: wine-wow64 < 10.4-6
%endif

%ifarch aarch64
# CUPS support uses dlopen - rhbz#1367537
Requires:       cups-libs
Requires:       freetype
Requires:       nss-mdns
Requires:       gnutls
Requires:       libXrender
Requires:       libXcursor
#dlopen in windowscodesc (fixes rhbz#1085075)
Requires:       libpng
Requires:       libpcap
Requires:       libv4l
Requires:       unixODBC
Requires:       SDL2
Requires:       vulkan-loader
Requires:       fex-emu-wine
%if 0%{?wine_staging}
Requires:       libva
%endif
%endif

Provides:       bundled(mingw-libjpeg) = 10
Provides:       bundled(mingw-mpg123-libs) = 1.33.5

%description core
Wine core package includes the basic wine stuff needed by all other packages.

%package systemd
Summary:        Systemd config for the wine binfmt handler
Requires:       systemd >= 23
BuildArch:      noarch
Requires(post):  systemd
Requires(postun): systemd
Conflicts:     wine-systemd
Provides:      wine-systemd = %{version}-%{release}

%description systemd
Register the wine binary handler for windows executables via systemd binfmt
handling. See man binfmt.d for further information.

%package filesystem
Summary:        Filesystem directories for wine
BuildArch:      noarch

Conflicts:     wine-filesystem
Provides:      wine-filesystem = %{version}-%{release}

%description filesystem
Filesystem directories and basic configuration for wine.

%package common
Summary:        Common files
Requires:       wine-core = %{version}-%{release}
BuildArch:      noarch

Conflicts:     wine-common
Provides:      wine-common = %{version}-%{release}

%description common
Common wine files and scripts.

%package desktop
Summary:        Desktop integration features for wine
Requires(post): desktop-file-utils >= 0.8
Requires(postun): desktop-file-utils >= 0.8
Requires:       wine-core = %{version}-%{release}
Requires:       wine-common = %{version}-%{release}
Requires:       wine-systemd = %{version}-%{release}
Requires:       hicolor-icon-theme
BuildArch:      noarch

Conflicts:     wine-desktop
Provides:      wine-desktop = %{version}-%{release}

%description desktop
Desktop integration features for wine, including mime-types and a binary format
handler service.

%package ntsync-autoload
Summary:       Kernel module load file for ntsync
BuildArch:     noarch
Conflicts:     ntsync-autoload
Provides:      ntsync-autoload = %{version}-%{release}
Provides:      wine-git-ntsync = %{version}-%{release}
Obsoletes:     wine-git-ntsync < %{version}-%{release}

%description ntsync-autoload
Kernel module load file for ntsync

%package winefonts
Summary:       Wine font files
BuildArch:     noarch
Obsoletes:     wine-fonts < 10.16
# arial-fonts are available with wine-staging patchset, only.
%if 0%{?wine_staging}
Requires:      wine-arial-winefonts = %{version}-%{release}
%else
# 0%%{?wine_staging}
Obsoletes:     wine-arial-winefonts <= %{version}-%{release}
%endif
# 0%%{?wine_staging}
Requires:      wine-courier-winefonts = %{version}-%{release}
Requires:      wine-fixedsys-winefonts = %{version}-%{release}
Requires:      wine-small-winefonts = %{version}-%{release}
Requires:      wine-system-winefonts = %{version}-%{release}
Requires:      wine-marlett-winefonts = %{version}-%{release}
Requires:      wine-ms-sans-serif-winefonts = %{version}-%{release}
Requires:      wine-tahoma-winefonts = %{version}-%{release}
# times-new-roman-fonts are available with wine_staging-patchset, only.
%if 0%{?wine_staging}
Requires:      wine-times-new-roman-winefonts = %{version}-%{release}
%else
# 0%%{?wine_staging}
Obsoletes:     wine-times-new-roman-winefonts <= %{version}-%{release}
Obsoletes:     wine-times-new-roman-winefonts-system <= %{version}-%{release}
%endif
# 0%%{?wine_staging}
Requires:      wine-symbol-winefonts = %{version}-%{release}
Requires:      wine-webdings-winefonts = %{version}-%{release}
Requires:      wine-wingdings-winefonts = %{version}-%{release}
# intermediate fix for #593140
Requires:      liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts
Requires:      liberation-narrow-fonts

Conflicts:     wine-winefonts
Provides:      wine-winefonts = %{version}-%{release}

%description winefonts
%{summary}

%if 0%{?wine_staging}
%package arial-winefonts
Summary:       Wine Arial font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-arial-fonts < 10.16

Conflicts:     wine-arial-winefonts
Provides:      wine-arial-winefonts = %{version}-%{release}

%description arial-winefonts
%{summary}
%endif
# 0%%{?wine_staging}

%package courier-winefonts
Summary:       Wine Courier font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-courier-fonts < 10.16

Conflicts:     wine-courier-winefonts
Provides:      wine-courier-winefonts = %{version}-%{release}

%description courier-winefonts
%{summary}

%package fixedsys-winefonts
Summary:       Wine Fixedsys font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-fixedsys-fonts < 10.16

Conflicts:     wine-fixedsys-winefonts
Provides:      wine-fixedsys-winefonts = %{version}-%{release}

%description fixedsys-winefonts
%{summary}

%package small-winefonts
Summary:       Wine Small font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-small-fonts < 10.16

Conflicts:     wine-small-winefonts
Provides:      wine-small-winefonts = %{version}-%{release}

%description small-winefonts
%{summary}

%package system-winefonts
Summary:       Wine System font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-system-fonts < 10.16

Conflicts:     wine-system-winefonts
Provides:      wine-system-winefonts = %{version}-%{release}

%description system-winefonts
%{summary}


%package marlett-winefonts
Summary:       Wine Marlett font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-marlett-fonts < 10.16

Conflicts:     wine-marlett-winefonts
Provides:      wine-marlett-winefonts = %{version}-%{release}

%description marlett-winefonts
%{summary}


%package ms-sans-serif-winefonts
Summary:       Wine MS Sans Serif font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-ms-sans-serif-fonts < 10.16

Conflicts:     wine-ms-sans-serif-winefonts
Provides:      wine-ms-sans-serif-winefonts = %{version}-%{release}

%description ms-sans-serif-winefonts
%{summary}

# rhbz#693180
# http://lists.fedoraproject.org/pipermail/devel/2012-June/168153.html
%package tahoma-winefonts
Summary:       Wine Tahoma font family
BuildArch:     noarch
Requires:      wine-filesystem = %{version}-%{release}
Obsoletes:     wine-tahoma-fonts < 10.16

Conflicts:     wine-tahoma-winefonts
Provides:      wine-tahoma-winefonts = %{version}-%{release}

%description tahoma-winefonts
%{summary}
Please note: If you want system integration for wine tahoma fonts install the
wine-tahoma-fonts-system package.

%package tahoma-fonts-system
Summary:       Wine Tahoma font family system integration
BuildArch:     noarch
Requires:      fontpackages-filesystem
Requires:      wine-tahoma-winefonts = %{version}-%{release}

Conflicts:     wine-tahoma-winefonts-system
Provides:      wine-tahoma-winefonts-system = %{version}-%{release}

%description tahoma-fonts-system
%{summary}

%if 0%{?wine_staging}
%package times-new-roman-winefonts
Summary:       Wine Times New Roman font family
BuildArch:     noarch
Requires:      wine-filesystem = %{version}-%{release}
Obsoletes:     wine-times-new-roman-fonts < 10.16

Conflicts:     wine-times-new-roman-winefonts
Provides:      wine-times-new-roman-winefonts = %{version}-%{release}

%description times-new-roman-winefonts
%{summary}
Please note: If you want system integration for wine times new roman fonts install the
wine-times-new-roman-fonts-system package.

%package times-new-roman-fonts-system
Summary:       Wine Times New Roman font family system integration
BuildArch:     noarch
Requires:      fontpackages-filesystem
Requires:      wine-times-new-roman-winefonts = %{version}-%{release}

Conflicts:     wine-times-new-roman-winefonts-system
Provides:      wine-times-new-roman-winefonts-system = %{version}-%{release}

%description times-new-roman-fonts-system
%{summary}
%endif

%package symbol-winefonts
Summary:       Wine Symbol font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-symbol-fonts < 10.16

Conflicts:     wine-symbol-winefonts
Provides:      wine-symbol-winefonts = %{version}-%{release}

%description symbol-winefonts
%{summary}

%package webdings-winefonts
Summary:       Wine Webdings font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-webdings-fonts < 10.16

Conflicts:     wine-webdings-winefonts
Provides:      wine-webdings-winefonts = %{version}-%{release}

%description webdings-winefonts
%{summary}

%package wingdings-winefonts
Summary:       Wine Wingdings font family
BuildArch:     noarch
Requires:      fontpackages-filesystem
Obsoletes:     wine-wingdings-fonts < 10.16

Conflicts:     wine-wingdings-winefonts
Provides:      wine-wingdings-winefonts = %{version}-%{release}

%description wingdings-winefonts
%{summary}
Please note: If you want system integration for wine wingdings fonts install the
wine-wingdings-fonts-system package.

%package wingdings-fonts-system
Summary:       Wine Wingdings font family system integration
BuildArch:     noarch
Requires:      fontpackages-filesystem
Requires:      wine-wingdings-winefonts = %{version}-%{release}

Conflicts:     wine-wingdings-winefonts-system
Provides:      wine-wingdings-winefonts-system = %{version}-%{release}

%description wingdings-fonts-system
%{summary}


%package ldap
Summary: LDAP support for wine
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-ldap
Provides:      wine-ldap%{?_isa} = %{version}-%{release}
Provides:      wine-ldap = %{version}-%{release}

%description ldap
LDAP support for wine

%package cms
Summary: Color Management for wine
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-cms
Provides:      wine-cms%{?_isa} = %{version}-%{release}
Provides:      wine-cms = %{version}-%{release}

%description cms
Color Management for wine

%package smartcard
Summary: Smart card support for wine
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-smartcard
Provides:      wine-smartcard%{?_isa} = %{version}-%{release}
Provides:      wine-smartcard = %{version}-%{release}

%description smartcard
Smart card support for wine

%package twain
Summary: Twain support for wine
Requires: wine-core = %{version}-%{release}
%ifarch %{ix86}
Requires: sane-backends-libs(x86-32)
%endif
%ifarch x86_64
Requires: sane-backends-libs(x86-64)
%endif
%ifarch aarch64
Requires: sane-backends-libs
%endif

Conflicts:     wine-twain
Provides:      wine-twain%{?_isa} = %{version}-%{release}
Provides:      wine-twain = %{version}-%{release}

%description twain
Twain support for wine

%package devel
Summary: Wine development environment
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-devel
Provides:      wine-devel%{?_isa} = %{version}-%{release}
Provides:      wine-devel = %{version}-%{release}

%description devel
Header, include files and library definition files for developing applications
with the Wine Windows(TM) emulation libraries.

%package pulseaudio
Summary: Pulseaudio support for wine
Requires: wine-core = %{version}-%{release}
# midi output
Requires: wine-alsa%{?_isa} = %{version}-%{release}

Conflicts:     wine-pulseaudio
Provides:      wine-pulseaudio%{?_isa} = %{version}-%{release}
Provides:      wine-pulseaudio = %{version}-%{release}

%description pulseaudio
This package adds a pulseaudio driver for wine.

%package alsa
Summary: Alsa support for wine
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-alsa
Provides:      wine-alsa%{?_isa} = %{version}-%{release}
Provides:      wine-alsa = %{version}-%{release}

%description alsa
This package adds an alsa driver for wine.

%if 0%{?opencl}
%package opencl
Summary: OpenCL support for wine
Requires: wine-core = %{version}-%{release}

Conflicts:     wine-opencl
Provides:      wine-opencl%{?_isa} = %{version}-%{release}
Provides:      wine-opencl = %{version}-%{release}

%description opencl
This package adds the opencl driver for wine.
%endif

%prep
%setup -qn wine-%{shortcommit}
%patch -P 511 -p1 -b.cjk

%if 0%{?wine_staging}
# setup and apply wine-staging patches
gzip -dc %{SOURCE900} | tar -xf - --strip-components=1

# ntdll-guard_page is upstream since wine d66f0c9
staging/patchinstall.py DESTDIR="`pwd`" --all -W server-Stored_ACLs \
    $(test -d patches/ntdll-guard_page && echo -W ntdll-guard_page)

%endif
# 0%%{?wine_staging}

%ifarch aarch64
%if 0%{?fedora} >= 45
sed -i 's/printf "%s\\n"/printf '"'"'%s\\n'"'"'/g'  %{PATCH600}
%endif

%patch -P 600 -p1 -F3
%patch -P 602 -p1 -F3
%patch -P 603 -p1
%patch -P 604 -p1
%patch -P 605 -p1
%patch -P 606 -p1
%patch -P 607 -p1
%patch -P 608 -p1
%patch -P 609 -p1
%patch -P 610 -p1
%patch -P 611 -p1
%patch -P 612 -p1
%patch -P 613 -p1
%patch -P 614 -p1
%patch -P 615 -p1
%patch -P 616 -p1
%patch -P 617 -p1
%patch -P 618 -p1
%patch -P 619 -p1
%patch -P 621 -p1
%patch -P 622 -p1
%patch -P 623 -p1
%patch -P 624 -p1
%patch -P 625 -p1
%patch -P 626 -p1
%patch -P 627 -p1
%patch -P 628 -p1
%patch -P 629 -p1
%patch -P 630 -p1
%patch -P 631 -p1
%patch -P 632 -p1
%patch -P 633 -p1
%patch -P 634 -p1
%patch -P 635 -p1
%patch -P 636 -p1
%patch -P 637 -p1
%patch -P 638 -p1
%patch -P 639 -p1
%patch -P 640 -p1
%patch -P 641 -p1
%patch -P 642 -p1
%patch -P 643 -p1
%patch -P 644 -p1
%patch -P 645 -p1
%patch -P 646 -p1
%patch -P 647 -p1
%patch -P 648 -p1
%patch -P 649 -p1
%patch -P 651 -p1
%patch -P 652 -p1
%patch -P 653 -p1
%patch -P 654 -p1
%patch -P 655 -p1
%patch -P 656 -p1
%patch -P 657 -p1
%patch -P 658 -p1
%patch -P 659 -p1
%patch -P 660 -p1
%patch -P 661 -p1
%patch -P 662 -p1
%endif

%build
# This package uses top level ASM constructs which are incompatible with LTO.
# Top level ASMs are often used to implement symbol versioning.  gcc-10
# introduces a new mechanism for symbol versioning which works with LTO.
# Converting packages to use that mechanism instead of toplevel ASMs is
# recommended.
# Disable LTO
%define _lto_cflags %{nil}

# disable fortify as it breaks wine
# http://bugs.winehq.org/show_bug.cgi?id=24606
# http://bugs.winehq.org/show_bug.cgi?id=25073
%undefine _fortify_level
# Disable Red Hat specs for package notes (Fedora 38+) and annobin.
# MinGW GCC does not support these options.
export LDFLAGS="$(echo "%{build_ldflags}" | sed -e 's/-Wl,-z,relro//' -e 's/-Wl,--build-id=sha1//' -e 's/-specs=\/usr\/lib\/rpm\/redhat\/redhat-package-notes//' -e 's/-specs=\/usr\/lib\/rpm\/redhat\/redhat-annobin-cc1//')"
%ifarch x86_64
export CFLAGS="$(echo "%{optflags}" | sed -e 's/-O2//' -e 's/-fcf-protection//' -e 's/-fstack-protector-strong//' -e 's/-fstack-clash-protection//' -e 's/-specs=\/usr\/lib\/rpm\/redhat\/redhat-annobin-cc1//') -O2"
%else
export CFLAGS="$(echo "%{optflags}" | sed -e 's/-fcf-protection//' -e 's/-fstack-protector-strong//' -e 's/-fstack-clash-protection//' -e 's/-specs=\/usr\/lib\/rpm\/redhat\/redhat-annobin-cc1//')"
%endif

%ifarch  aarch64
# Wine enabled -Wl,-WX that turns linker warnings into errors
# Fedora passes '--as-needed' for all binaries and this is a warning from the linker, now an error, so disable flag for now
sed -i 's/-Wl,-WX//g' configure

# Remove branch protection flag that breaks wine on Apple M2 architecture (armv8.6-a)
export CFLAGS="$(echo "$CFLAGS" | sed -e 's/-mbranch-protection=standard//')"
%endif

# required so that both Linux and Windows development files can be found
unset PKG_CONFIG_PATH

# _libdir was restructured and must use a new prefix until at least Fedora 45
%global _x_libdir %{_libdir}
%if %{with new_wow64}
%global _libdir %{_libdir}/wine-wow64
%endif

%configure \
 --sysconfdir=%{_sysconfdir}/wine \
 --x-includes=%{_includedir} --x-libraries=%{_x_libdir} \
 --with-dbus \
 --with-x \
%ifarch x86_64 aarch64
 --enable-win64 \
%ifarch x86_64
%if %{with new_wow64}
 --enable-archs=i386,x86_64 \
%else
 --with-system-dllpath=%{mingw64_bindir} \
%endif
%endif
%endif
%ifarch aarch64
 --enable-archs=arm64ec,aarch64,i386 \
 --with-mingw=clang \
%endif
%ifarch %{ix86}
 --with-system-dllpath=%{mingw32_bindir} \
%endif
%{?wine_staging: --with-xattr} \
 --enable-crtdll \
 --enable-ctl3d32 \
 --enable-d3d8 \
 --enable-d3dim \
 --enable-d3dim700 \
 --enable-dmband \
 --enable-dmcompos \
 --enable-dmime \
 --enable-dmscript \
 --enable-dmstyle \
 --enable-dplay \
 --enable-dplayx \
 --enable-dpwsockx \
 --enable-iccvid \
 --enable-iprop \
 --enable-msscript_ocx \
 --enable-msvcp70 \
 --enable-msvcp71 \
 --enable-msvcr70 \
 --enable-msvcr71 \
 --enable-msvcrt20 \
 --enable-msvcrt40 \
 --enable-msvcrtd \
 --enable-olecli32 \
 --enable-olepro32 \
 --enable-olethk32 \
 --enable-vdmdbg \
 --disable-tests

%make_build TARGETFLAGS=""

%install

%make_install \
        LDCONFIG=/bin/true \
        UPDATE_DESKTOP_DATABASE=/bin/true

# setup for alternatives usage
%ifarch x86_64 aarch64
mv %{buildroot}%{_bindir}/wine %{buildroot}%{_bindir}/wine64
mv %{buildroot}%{_bindir}/wineserver %{buildroot}%{_bindir}/wineserver64
%endif
%ifarch %{ix86}
mv %{buildroot}%{_bindir}/wine %{buildroot}%{_bindir}/wine32
mv %{buildroot}%{_bindir}/wineserver %{buildroot}%{_bindir}/wineserver32
%endif
touch %{buildroot}%{_bindir}/wine
touch %{buildroot}%{_bindir}/wineserver
mv %{buildroot}%{_libdir}/wine/%{winepedir}/dxgi.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-dxgi.dll
%ifarch %{ix86}
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d8.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d8.dll
%endif
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d9.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d9.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d10.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10_1.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d10_1.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10core.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d10core.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d11.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d11.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d12.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d12.dll
mv %{buildroot}%{_libdir}/wine/%{winepedir}/d3d12core.dll %{buildroot}%{_libdir}/wine/%{winepedir}/wine-d3d12core.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/dxgi.dll
%ifarch %{ix86}
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d8.dll
%endif
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d9.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10_1.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d10core.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d11.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d12.dll
touch %{buildroot}%{_libdir}/wine/%{winepedir}/d3d12core.dll
%if %[ %{__isa_bits} == 64 && %{with new_wow64} ]
mv %{buildroot}%{_libdir}/wine/i386-windows/dxgi.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-dxgi.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d9.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d9.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d10.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d10.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d10_1.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d10_1.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d10core.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d10core.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d11.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d11.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d8.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d8.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d12.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d12.dll
mv %{buildroot}%{_libdir}/wine/i386-windows/d3d12core.dll %{buildroot}%{_libdir}/wine/i386-windows/wine-d3d12core.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/dxgi.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d9.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d10.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d10_1.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d10core.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d11.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d8.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d12.dll
touch %{buildroot}%{_libdir}/wine/i386-windows/d3d12core.dll
%endif

# setup new wow64
%if %{with new_wow64}
#
%else
%ifarch x86_64
ln -sf /usr/lib/wine/i386-unix %{buildroot}%{_libdir}/wine/i386-unix
ln -sf /usr/lib/wine/i386-windows %{buildroot}%{_libdir}/wine/i386-windows
%endif
%ifarch %{ix86}
ln -sf /usr/lib64/wine/x86_64-unix %{buildroot}%{_libdir}/wine/x86_64-unix
ln -sf /usr/lib64/wine/x86_64-windows %{buildroot}%{_libdir}/wine/x86_64-windows
%endif
%endif

# remove rpath
chrpath --delete %{buildroot}%{_bindir}/wmc
chrpath --delete %{buildroot}%{_bindir}/wrc
%ifarch x86_64 aarch64
chrpath --delete %{buildroot}%{_bindir}/wine64
chrpath --delete %{buildroot}%{_bindir}/wineserver64
%else
chrpath --delete %{buildroot}%{_bindir}/wine32
chrpath --delete %{buildroot}%{_bindir}/wineserver32
%endif

mkdir -p %{buildroot}%{_sysconfdir}/wine

# Allow users to launch Windows programs by just clicking on the .exe file...
mkdir -p %{buildroot}%{_binfmtdir}
install -p -c -m 644 %{SOURCE1} %{buildroot}%{_binfmtdir}/wine.conf

# add wine dir to desktop
mkdir -p %{buildroot}%{_sysconfdir}/xdg/menus/applications-merged
install -p -m 644 %{SOURCE200} \
%{buildroot}%{_sysconfdir}/xdg/menus/applications-merged/wine.menu
mkdir -p %{buildroot}%{_datadir}/desktop-directories
install -p -m 644 %{SOURCE201} \
%{buildroot}%{_datadir}/desktop-directories/Wine.directory

# add gecko dir
mkdir -p %{buildroot}%{_datadir}/wine/gecko

# add mono dir
mkdir -p %{buildroot}%{_datadir}/wine/mono

# extract and install icons
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/scalable/apps

# This replacement masks a composite program icon .SVG down
# so that only its full-size scalable icon is visible
PROGRAM_ICONFIX='s/height="272"/height="256"/;'\
's/width="632"/width="256"\n'\
'   x="368"\n'\
'   y="8"\n'\
'   viewBox="368, 8, 256, 256"/;'
MAIN_ICONFIX='s/height="272"/height="256"/;'\
's/width="632"/width="256"\n'\
'   x="8"\n'\
'   y="8"\n'\
'   viewBox="8, 8, 256, 256"/;'

# This icon file is still in the legacy format
install -p -m 644 dlls/user32/resources/oic_winlogo.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/wine.svg
sed -i -e "$MAIN_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/wine.svg

# The rest come from programs/, and contain larger scalable icons
# with a new layout that requires the PROGRAM_ICONFIX sed adjustment
install -p -m 644 programs/notepad/notepad.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/notepad.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/notepad.svg

install -p -m 644 programs/regedit/regedit.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/regedit.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/regedit.svg

install -p -m 644 programs/msiexec/msiexec.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/msiexec.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/msiexec.svg

install -p -m 644 programs/winecfg/winecfg.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winecfg.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winecfg.svg

install -p -m 644 programs/winefile/winefile.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winefile.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winefile.svg

install -p -m 644 programs/winemine/winemine.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winemine.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winemine.svg

install -p -m 644 programs/winhlp32/winhelp.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winhelp.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winhelp.svg

install -p -m 644 programs/wordpad/wordpad.svg \
 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/wordpad.svg
sed -i -e "$PROGRAM_ICONFIX" %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/wordpad.svg

# install desktop files
desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE100}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE101}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE102}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE103}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE104}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE105}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE106}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE107}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE108}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE109}

desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  --delete-original \
  %{buildroot}%{_datadir}/applications/wine.desktop

#mime-types
desktop-file-install \
  --dir=%{buildroot}%{_datadir}/applications \
  %{SOURCE300}

cp -p %{SOURCE2} README-FEDORA

cp -p %{SOURCE502} README-tahoma

mkdir -p %{buildroot}%{_sysconfdir}/ld.so.conf.d/


# install Tahoma font for system package
install -p -m 0755 -d %{buildroot}/%{_datadir}/fonts/wine-tahoma-fonts
pushd %{buildroot}/%{_datadir}/fonts/wine-tahoma-fonts
ln -s ../../wine/fonts/tahoma.ttf tahoma.ttf
ln -s ../../wine/fonts/tahomabd.ttf tahomabd.ttf
popd

# add config and readme for tahoma
install -m 0755 -d %{buildroot}%{_fontconfig_templatedir} \
                   %{buildroot}%{_fontconfig_confdir}
install -p -m 0644 %{SOURCE501} %{buildroot}%{_fontconfig_templatedir}/20-wine-tahoma-nobitmaps.conf

ln -s %{_fontconfig_templatedir}/20-wine-tahoma-nobitmaps.conf \
      %{buildroot}%{_fontconfig_confdir}/20-wine-tahoma-nobitmaps.conf

%if 0%{?wine_staging}
# install Times New Roman font for system package
install -p -m 0755 -d %{buildroot}/%{_datadir}/fonts/wine-times-new-roman-fonts
pushd %{buildroot}/%{_datadir}/fonts/wine-times-new-roman-fonts
ln -s ../../wine/fonts/times.ttf times.ttf
popd
%endif

# install Wingdings font for system package
install -p -m 0755 -d %{buildroot}/%{_datadir}/fonts/wine-wingdings-fonts
pushd %{buildroot}/%{_datadir}/fonts/wine-wingdings-fonts
ln -s ../../wine/fonts/wingding.ttf wingding.ttf
popd

# clean readme files
pushd documentation
for lang in de es fi fr hu it ja ko nl no pt_br pt ru sv tr uk zh_cn;
do iconv -f iso8859-1 -t utf-8 README-$lang.md > \
 README-$lang.md.conv && mv -f README-$lang.md.conv README-$lang.md
done;
popd

rm -f %{buildroot}%{_initrddir}/wine

# install and validate AppData file
mkdir -p %{buildroot}/%{_metainfodir}/
install -p -m 0644 %{SOURCE150} %{buildroot}/%{_metainfodir}/%{name}.appdata.xml
appstream-util validate-relax --nonet %{buildroot}/%{_metainfodir}/%{name}.appdata.xml

mkdir -p %{buildroot}%{_modulesloaddir}
install -m 644 -p %{SOURCE400} %{buildroot}%{_modulesloaddir}/ntsync.conf

%post systemd
%binfmt_apply wine.conf

%postun systemd
if [ $1 -eq 0 ]; then
/bin/systemctl try-restart systemd-binfmt.service || :
fi

%ldconfig_post core

%pretrans -p <lua> core
%ifarch x86_64 aarch64
%define _oldlibdir /usr/lib64
%else
%define _oldlibdir /usr/lib
%endif
oldPath = "%{_oldlibdir}/wine/%{winepedir}/wine-dxgi.dll"
opStat = posix.stat(oldPath)
if opStat and opStat.type == "regular" then
for _, alt in ipairs({"dxgi", "d3d8", "d3d9", "d3d10core", "d3d10_1", "d3d10", "d3d11", "d3d12", "d3d12core"}) do
os.execute("%{_sbindir}/alternatives --remove 'wine-" .. alt .. "%{?_isa}' %{_oldlibdir}/wine/%{winepedir}/wine-" .. alt .. ".dll")
%if %[ %{__isa_bits} == 64 && %{with new_wow64} ]
os.execute("%{_sbindir}/alternatives --remove 'wine-" .. alt .. "(x86-32)' %{_oldlibdir}/wine/i386-windows/wine-" .. alt .. ".dll")
%endif
end
end

%posttrans core
# handle upgrades for a few package updates
rm -f %{_libdir}/wine/%{winepedirs}/d3d8.dll
rm -f %{_bindir}/wine-preloader
%ifnarch %{ix86}
%{_sbindir}/alternatives --remove 'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d8.dll 2>/dev/null || :
%endif
%ifarch x86_64 aarch64
%{_sbindir}/alternatives --remove wine %{_bindir}/wine64
%{_sbindir}/alternatives --install %{_bindir}/wine \
  wine %{_bindir}/wine64 20
%{_sbindir}/alternatives --install %{_bindir}/wineserver \
  wineserver %{_bindir}/wineserver64 20
%else
%{_sbindir}/alternatives --remove wine %{_bindir}/wine32
%{_sbindir}/alternatives --install %{_bindir}/wine \
  wine %{_bindir}/wine32 10
%{_sbindir}/alternatives --install %{_bindir}/wineserver \
  wineserver %{_bindir}/wineserver32 10
%endif
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/dxgi.dll \
  'wine-dxgi%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-dxgi.dll 10
%ifarch %{ix86}
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d8.dll \
  'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d8.dll 10
%endif
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d9.dll \
  'wine-d3d9%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d9.dll 10
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d10core.dll \
  'wine-d3d10core%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d10core.dll 10
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d10.dll \
  'wine-d3d10%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d10.dll 10 \
  --slave  %{_libdir}/wine/%{winepedir}/d3d10_1.dll 'wine-d3d10_1%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d10_1.dll
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d11.dll \
  'wine-d3d11%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d11.dll 10 || :
for dll in d3d12 d3d12core; do
  [ -L %{_libdir}/wine/%{winepedir}/$dll.dll ] || rm -f %{_libdir}/wine/%{winepedir}/$dll.dll
done
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d12.dll \
  'wine-d3d12%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d12.dll 10 \
  --slave %{_libdir}/wine/%{winepedir}/d3d12core.dll 'wine-d3d12core%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d12core.dll || :
%if %[ %{__isa_bits} == 64 && %{with new_wow64} ]
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/dxgi.dll \
  'wine-dxgi(x86-32)' %{_libdir}/wine/i386-windows/wine-dxgi.dll 10
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d9.dll \
  'wine-d3d9(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d9.dll 10
if %{_sbindir}/alternatives --display 'wine-d3d10(x86-32)' 2>/dev/null | grep -q 'wine-d3d10core(x86-32)'; then
  %{_sbindir}/alternatives --remove 'wine-d3d10(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10.dll
fi
for dll in d3d12 d3d12core; do
  [ -L %{_libdir}/wine/i386-windows/$dll.dll ] || rm -f %{_libdir}/wine/i386-windows/$dll.dll
done
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d8.dll \
  'wine-d3d8(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d8.dll 10
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d10core.dll \
  'wine-d3d10core(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10core.dll 10
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d10.dll \
  'wine-d3d10(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10.dll 10 \
  --slave  %{_libdir}/wine/i386-windows/d3d10_1.dll 'wine-d3d10_1(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10_1.dll
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d12.dll \
  'wine-d3d12(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d12.dll 10 \
  --slave %{_libdir}/wine/i386-windows/d3d12core.dll 'wine-d3d12core(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d12core.dll || :
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d11.dll \
  'wine-d3d11(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d11.dll 10 || :
%endif

%postun core
%{?ldconfig}
if [ $1 -eq 0 ] ; then
%ifarch x86_64 aarch64
  %{_sbindir}/alternatives --remove wine %{_bindir}/wine64
  %{_sbindir}/alternatives --remove wineserver %{_bindir}/wineserver64
%else
  %{_sbindir}/alternatives --remove wine %{_bindir}/wine32
  %{_sbindir}/alternatives --remove wineserver %{_bindir}/wineserver32
%endif
  %{_sbindir}/alternatives --remove 'wine-dxgi%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-dxgi.dll
%ifarch %{ix86}
  %{_sbindir}/alternatives --remove 'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d8.dll
%endif
  %{_sbindir}/alternatives --remove 'wine-d3d9%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d9.dll
  %{_sbindir}/alternatives --remove 'wine-d3d10core%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d10core.dll
  %{_sbindir}/alternatives --remove 'wine-d3d10%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d10.dll
  %{_sbindir}/alternatives --remove 'wine-d3d11%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d11.dll || :
  %{_sbindir}/alternatives --remove 'wine-d3d12%{?_isa}' %{_libdir}/wine/%{winepedir}/wine-d3d12.dll || :
%if %[ %{__isa_bits} == 64 && %{with new_wow64} ]
  %{_sbindir}/alternatives --remove 'wine-dxgi(x86-32)' %{_libdir}/wine/i386-windows/wine-dxgi.dll
  %{_sbindir}/alternatives --remove 'wine-d3d9(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d9.dll
  %{_sbindir}/alternatives --remove 'wine-d3d8(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d8.dll
  %{_sbindir}/alternatives --remove 'wine-d3d10core(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10core.dll
  %{_sbindir}/alternatives --remove 'wine-d3d10(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d10.dll
  %{_sbindir}/alternatives --remove 'wine-d3d12(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d12.dll || :
  %{_sbindir}/alternatives --remove 'wine-d3d11(x86-32)' %{_libdir}/wine/i386-windows/wine-d3d11.dll || :
%endif
fi

%ldconfig_scriptlets ldap

%ldconfig_scriptlets cms

%ldconfig_scriptlets twain

%ldconfig_scriptlets alsa

%files
# meta package

%files core
%license LICENSE
%license COPYING.LIB
%doc ANNOUNCE.md
%doc AUTHORS
%doc README-FEDORA
%doc README.md
%doc VERSION
# do not include huge changelogs .OLD .ALPHA .BETA (#204302)
%doc documentation/README-*
%{_bindir}/msidb
%{_bindir}/winedump
%{_libdir}/wine/%{winepedirs}/explorer.exe
%{_libdir}/wine/%{winepedirs}/cabarc.exe
%{_libdir}/wine/%{winepedirs}/control.exe
%{_libdir}/wine/%{winepedirs}/cmd.exe
%{_libdir}/wine/%{winepedirs}/dxdiag.exe
%{_libdir}/wine/%{winepedirs}/notepad.exe
%{_libdir}/wine/%{winepedirs}/plugplay.exe
%{_libdir}/wine/%{winepedirs}/progman.exe
%{_libdir}/wine/%{winepedirs}/runas.exe
%{_libdir}/wine/%{winepedirs}/taskmgr.exe
%{_libdir}/wine/%{winepedirs}/winedbg.exe
%{_libdir}/wine/%{winepedirs}/winefile.exe
%{_libdir}/wine/%{winepedirs}/winemine.exe
%{_libdir}/wine/%{winepedirs}/winemsibuilder.exe
%{_libdir}/wine/%{winepedirs}/winepath.exe
%{_libdir}/wine/%{winepedirs}/winmgmt.exe
%{_libdir}/wine/%{winepedirs}/winver.exe
%{_libdir}/wine/%{winepedirs}/wordpad.exe
%{_libdir}/wine/%{winepedirs}/write.exe
%{_libdir}/wine/%{winepedirs}/wusa.exe

%ifarch aarch64
%{_libdir}/wine/%{winepedir}/xtajit64.dll
%endif

%ifarch %{ix86}
%{_bindir}/wine32
%{_bindir}/wineserver32
%endif

%ifarch x86_64 aarch64
%{_bindir}/wine64
%{_bindir}/wineserver64
%endif

%ghost %{_bindir}/wine
%ghost %{_bindir}/wineserver

%dir %{_libdir}/wine

%{_libdir}/wine/%{winepedirs}/attrib.exe
%{_libdir}/wine/%{winepedirs}/arp.exe
%{_libdir}/wine/%{winepedirs}/aspnet_regiis.exe
%{_libdir}/wine/%{winepedirs}/cacls.exe
%{_libdir}/wine/%{winepedirs}/certutil.exe
%{_libdir}/wine/%{winepedirs}/conhost.exe
%{_libdir}/wine/%{winepedirs}/cscript.exe
%{_libdir}/wine/%{winepedirs}/dism.exe
%{_libdir}/wine/%{winepedirs}/dllhost.exe
%{_libdir}/wine/%{winepedirs}/dplaysvr.exe
%ifarch %{ix86} x86_64 aarch64
%{_libdir}/wine/%{winepedirs}/dpnsvr.exe
%endif
%{_libdir}/wine/%{winepedirs}/dpvsetup.exe
%{_libdir}/wine/%{winepedirs}/eject.exe
%{_libdir}/wine/%{winepedirs}/expand.exe
%{_libdir}/wine/%{winepedirs}/extrac32.exe
%{_libdir}/wine/%{winepedirs}/fc.exe
%{_libdir}/wine/%{winepedirs}/find.exe
%{_libdir}/wine/%{winepedirs}/findstr.exe
%{_libdir}/wine/%{winepedirs}/fsutil.exe
%{_libdir}/wine/%{winepedirs}/hostname.exe
%{_libdir}/wine/%{winepedirs}/ipconfig.exe
%{_libdir}/wine/%{winepedirs}/klist.exe
%{_libdir}/wine/%{winepedirs}/lsass.exe
%{_libdir}/wine/%{winepedirs}/makecab.exe
%{_libdir}/wine/%{winepedirs}/mshta.exe
%{_libdir}/wine/%{winepedirs}/msidb.exe
%{_libdir}/wine/%{winepedirs}/msiexec.exe
%{_libdir}/wine/%{winepedirs}/net.exe
%{_libdir}/wine/%{winepedirs}/netstat.exe
%{_libdir}/wine/%{winepedirs}/ngen.exe
%{_libdir}/wine/%{winepedirs}/ntoskrnl.exe
%{_libdir}/wine/%{winepedirs}/oleview.exe
%{_libdir}/wine/%{winepedirs}/ping.exe
%{_libdir}/wine/%{winepedirs}/pnputil.exe
%{_libdir}/wine/%{winepedirs}/powershell.exe
%{_libdir}/wine/%{winepedirs}/reg.exe
%{_libdir}/wine/%{winepedirs}/regasm.exe
%{_libdir}/wine/%{winepedirs}/regedit.exe
%{_libdir}/wine/%{winepedirs}/regsvcs.exe
%{_libdir}/wine/%{winepedirs}/regsvr32.exe
%{_libdir}/wine/%{winepedirs}/rpcss.exe
%{_libdir}/wine/%{winepedirs}/rundll32.exe
%{_libdir}/wine/%{winepedirs}/schtasks.exe
%{_libdir}/wine/%{winepedirs}/sdbinst.exe
%{_libdir}/wine/%{winepedirs}/secedit.exe
%{_libdir}/wine/%{winepedirs}/servicemodelreg.exe
%{_libdir}/wine/%{winepedirs}/services.exe
%{_libdir}/wine/%{winepedirs}/setx.exe
%{_libdir}/wine/%{winepedirs}/start.exe
%{_libdir}/wine/%{winepedirs}/tasklist.exe
%{_libdir}/wine/%{winepedirs}/termsv.exe
%{_libdir}/wine/%{winepedirs}/timeout.exe
%{_libdir}/wine/%{winepedirs}/view.exe
%{_libdir}/wine/%{winepedirs}/wevtutil.exe
%{_libdir}/wine/%{winepedirs}/where.exe
%{_libdir}/wine/%{winepedirs}/whoami.exe
%{_libdir}/wine/%{winepedirs}/wineboot.exe
%{_libdir}/wine/%{winepedirs}/winebrowser.exe
%{_libdir}/wine/%{winepedirs}/wineconsole.exe
%{_libdir}/wine/%{winepedirs}/winemenubuilder.exe
%{_libdir}/wine/%{winepedirs}/winecfg.exe
%{_libdir}/wine/%{winepedirs}/winedevice.exe
%{_libdir}/wine/%{winepedirs}/winhlp32.exe
%{_libdir}/wine/%{winepedirs}/wmplayer.exe
%{_libdir}/wine/%{winepedirs}/wscript.exe
%{_libdir}/wine/%{winepedirs}/uninstaller.exe

%if %{with new_wow64}
#
%else
%ifarch %{ix86}
%{_libdir}/wine/x86_64-unix
%{_libdir}/wine/x86_64-windows
%endif
%ifarch x86_64
%{_libdir}/wine/i386-unix
%{_libdir}/wine/i386-windows
%endif
%endif

%{_libdir}/wine/%{winepedirs}/acledit.dll
%{_libdir}/wine/%{winepedirs}/aclui.dll
%{_libdir}/wine/%{winepedirs}/activeds.dll
%{_libdir}/wine/%{winepedirs}/activeds.tlb
%{_libdir}/wine/%{winepedirs}/actxprxy.dll
%{_libdir}/wine/%{winepedirs}/adsldp.dll
%{_libdir}/wine/%{winepedirs}/adsldpc.dll
%{_libdir}/wine/%{winepedirs}/advapi32.dll
%{_libdir}/wine/%{winepedirs}/advpack.dll
%{_libdir}/wine/%{winepedirs}/amsi.dll
%{_libdir}/wine/%{winepedirs}/amstream.dll
%{_libdir}/wine/%{winepedirs}/apisetschema.dll
%{_libdir}/wine/%{winepedirs}/apphelp.dll
%{_libdir}/wine/%{winepedirs}/appwiz.cpl
%{_libdir}/wine/%{winepedirs}/appxdeploymentclient.dll
%{_libdir}/wine/%{winepedirs}/atl.dll
%{_libdir}/wine/%{winepedirs}/atl80.dll
%{_libdir}/wine/%{winepedirs}/atl90.dll
%{_libdir}/wine/%{winepedirs}/atl100.dll
%{_libdir}/wine/%{winepedirs}/atl110.dll
%{_libdir}/wine/%{winepedirs}/atlthunk.dll
%{_libdir}/wine/%{winepedirs}/atmlib.dll
%{_libdir}/wine/%{winepedirs}/authz.dll
%{_libdir}/wine/%{winepedirs}/avicap32.dll
%{_libdir}/wine/%{winesodir}/avicap32.so
%{_libdir}/wine/%{winepedirs}/avifil32.dll
%{_libdir}/wine/%{winepedirs}/avrt.dll
%{_libdir}/wine/%{winepedirs}/bcp47langs.dll
%{_libdir}/wine/%{winepedirs}/bcrypt.dll
%{_libdir}/wine/%{winepedirs}/bcryptprimitives.dll
%{_libdir}/wine/%{winepedirs}/bluetoothapis.dll
%{_libdir}/wine/%{winepedirs}/browseui.dll
%{_libdir}/wine/%{winepedirs}/bthprops.cpl
%{_libdir}/wine/%{winepedirs}/cabinet.dll
%{_libdir}/wine/%{winepedirs}/capabilityaccessmanagerclient.dll
%{_libdir}/wine/%{winepedirs}/cards.dll
%{_libdir}/wine/%{winepedirs}/cdosys.dll
%{_libdir}/wine/%{winepedirs}/cfgmgr32.dll
%{_libdir}/wine/%{winepedirs}/chakra.dll
%{_libdir}/wine/%{winepedirs}/chcp.com
%{_libdir}/wine/%{winepedirs}/cldapi.dll
%{_libdir}/wine/%{winepedirs}/clock.exe
%{_libdir}/wine/%{winepedirs}/clusapi.dll
%{_libdir}/wine/%{winepedirs}/cng.sys
%{_libdir}/wine/%{winepedirs}/colorcnv.dll
%{_libdir}/wine/%{winepedirs}/combase.dll
%{_libdir}/wine/%{winepedirs}/comcat.dll
%{_libdir}/wine/%{winepedirs}/comctl32.dll
%{_libdir}/wine/%{winepedirs}/comctl32_v6.dll
%{_libdir}/wine/%{winepedirs}/comdlg32.dll
%{_libdir}/wine/%{winepedirs}/coml2.dll
%{_libdir}/wine/%{winepedirs}/compstui.dll
%{_libdir}/wine/%{winepedirs}/comsvcs.dll
%{_libdir}/wine/%{winepedirs}/concrt140.dll
%{_libdir}/wine/%{winepedirs}/connect.dll
%{_libdir}/wine/%{winepedirs}/coremessaging.dll
%{_libdir}/wine/%{winepedirs}/credui.dll
%{_libdir}/wine/%{winepedirs}/crtdll.dll
%{_libdir}/wine/%{winesodir}/crypt32.so
%{_libdir}/wine/%{winepedirs}/crypt32.dll
%{_libdir}/wine/%{winepedirs}/cryptbase.dll
%{_libdir}/wine/%{winepedirs}/cryptdlg.dll
%{_libdir}/wine/%{winepedirs}/cryptdll.dll
%{_libdir}/wine/%{winepedirs}/cryptext.dll
%{_libdir}/wine/%{winepedirs}/cryptnet.dll
%{_libdir}/wine/%{winepedirs}/cryptowinrt.dll
%{_libdir}/wine/%{winepedirs}/cryptsp.dll
%{_libdir}/wine/%{winepedirs}/cryptui.dll
%{_libdir}/wine/%{winepedirs}/cryptxml.dll
%{_libdir}/wine/%{winepedirs}/ctapi32.dll
%{_libdir}/wine/%{winesodir}/ctapi32.so
%{_libdir}/wine/%{winepedirs}/ctl3d32.dll
%{_libdir}/wine/%{winepedirs}/d2d1.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d10.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d10_1.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d10core.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d10.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d10_1.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d10core.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d11.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d11.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d12.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d12core.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d12.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d12core.dll
%{_libdir}/wine/%{winepedirs}/d3dcompiler_*.dll
%{_libdir}/wine/%{winepedirs}/d3dim.dll
%{_libdir}/wine/%{winepedirs}/d3dim700.dll
%{_libdir}/wine/%{winepedirs}/d3drm.dll
%{_libdir}/wine/%{winepedirs}/d3dx9_*.dll
%{_libdir}/wine/%{winepedirs}/d3dx10_*.dll
%{_libdir}/wine/%{winepedirs}/d3dx11_42.dll
%{_libdir}/wine/%{winepedirs}/d3dx11_43.dll
%{_libdir}/wine/%{winepedirs}/d3dxof.dll
%{_libdir}/wine/%{winepedirs}/dataexchange.dll
%{_libdir}/wine/%{winepedirs}/davclnt.dll
%{_libdir}/wine/%{winepedirs}/dbgeng.dll
%{_libdir}/wine/%{winepedirs}/dbghelp.dll
%{_libdir}/wine/%{winepedirs}/dciman32.dll
%{_libdir}/wine/%{winepedirs}/dcomp.dll
%{_libdir}/wine/%{winepedirs}/ddraw.dll
%{_libdir}/wine/%{winepedirs}/ddrawex.dll
%{_libdir}/wine/%{winepedirs}/desk.cpl
%{_libdir}/wine/%{winepedirs}/devenum.dll
%{_libdir}/wine/%{winepedirs}/dhcpcsvc.dll
%{_libdir}/wine/%{winepedirs}/dhcpcsvc6.dll
%{_libdir}/wine/%{winepedirs}/dhtmled.ocx
%{_libdir}/wine/%{winepedirs}/diasymreader.dll
%{_libdir}/wine/%{winepedirs}/difxapi.dll
%{_libdir}/wine/%{winepedirs}/dinput.dll
%{_libdir}/wine/%{winepedirs}/dinput8.dll
%{_libdir}/wine/%{winepedirs}/directmanipulation.dll
%{_libdir}/wine/%{winepedirs}/dispex.dll
%{_libdir}/wine/%{winepedirs}/dmband.dll
%{_libdir}/wine/%{winepedirs}/dmcompos.dll
%{_libdir}/wine/%{winepedirs}/dmime.dll
%{_libdir}/wine/%{winepedirs}/dmloader.dll
%{_libdir}/wine/%{winepedirs}/dmscript.dll
%{_libdir}/wine/%{winepedirs}/dmstyle.dll
%{_libdir}/wine/%{winepedirs}/dmsynth.dll
%{_libdir}/wine/%{winepedirs}/dmusic.dll
%{_libdir}/wine/%{winepedirs}/dmusic32.dll
%{_libdir}/wine/%{winepedirs}/dplay.dll
%{_libdir}/wine/%{winepedirs}/dplayx.dll
%{_libdir}/wine/%{winepedirs}/dpnaddr.dll
%{_libdir}/wine/%{winepedirs}/dpnet.dll
%{_libdir}/wine/%{winepedirs}/dpnhpast.dll
%{_libdir}/wine/%{winepedirs}/dpnhupnp.dll
%{_libdir}/wine/%{winepedirs}/dpnlobby.dll
%{_libdir}/wine/%{winepedirs}/dpvoice.dll
%{_libdir}/wine/%{winepedirs}/dpwsockx.dll
%{_libdir}/wine/%{winepedirs}/drmclien.dll
%{_libdir}/wine/%{winepedirs}/dsound.dll
%{_libdir}/wine/%{winepedirs}/dsdmo.dll
%{_libdir}/wine/%{winepedirs}/dsquery.dll
%{_libdir}/wine/%{winepedirs}/dsrole.dll
%{_libdir}/wine/%{winepedirs}/dssenh.dll
%{_libdir}/wine/%{winepedirs}/dsuiext.dll
%{_libdir}/wine/%{winepedirs}/dswave.dll
%{_libdir}/wine/%{winepedirs}/dwmapi.dll
%{_libdir}/wine/%{winepedirs}/dwrite.dll
%{_libdir}/wine/%{winesodir}/dwrite.so
%{_libdir}/wine/%{winepedirs}/dx8vb.dll
%{_libdir}/wine/%{winepedirs}/dxcore.dll
%{_libdir}/wine/%{winepedirs}/dxdiagn.dll
%ghost %{_libdir}/wine/%{winepedirs}/dxgi.dll
%{_libdir}/wine/%{winepedirs}/wine-dxgi.dll
%if 0%{?wine_staging}
%{_libdir}/wine/%{winepedirs}/dxgkrnl.sys
%{_libdir}/wine/%{winepedirs}/dxgmms1.sys
%endif
%{_libdir}/wine/%{winepedirs}/dxtrans.dll
%{_libdir}/wine/%{winepedirs}/dxva2.dll
%{_libdir}/wine/%{winepedirs}/esent.dll
%{_libdir}/wine/%{winepedirs}/evr.dll
%{_libdir}/wine/%{winepedirs}/explorerframe.dll
%{_libdir}/wine/%{winepedirs}/faultrep.dll
%{_libdir}/wine/%{winepedirs}/feclient.dll
%{_libdir}/wine/%{winepedirs}/fltlib.dll
%{_libdir}/wine/%{winepedirs}/fltmgr.sys
%{_libdir}/wine/%{winepedirs}/fntcache.dll
%{_libdir}/wine/%{winepedirs}/fontsub.dll
%{_libdir}/wine/%{winepedirs}/fusion.dll
%{_libdir}/wine/%{winepedirs}/fwpuclnt.dll
%{_libdir}/wine/%{winepedirs}/gameinput.dll
%{_libdir}/wine/%{winepedirs}/gameux.dll
%{_libdir}/wine/%{winepedirs}/gamingtcui.dll
%{_libdir}/wine/%{winepedirs}/gdi32.dll
%{_libdir}/wine/%{winepedirs}/gdiplus.dll
%{_libdir}/wine/%{winepedirs}/geolocation.dll
%{_libdir}/wine/%{winepedirs}/glu32.dll
%{_libdir}/wine/%{winepedirs}/gphoto2.ds
%{_libdir}/wine/%{winesodir}/gphoto2.so
%{_libdir}/wine/%{winepedirs}/gpkcsp.dll
%{_libdir}/wine/%{winepedirs}/graphicscapture.dll
%{_libdir}/wine/%{winepedirs}/hal.dll
%{_libdir}/wine/%{winepedirs}/hh.exe
%{_libdir}/wine/%{winepedirs}/hhctrl.ocx
%{_libdir}/wine/%{winepedirs}/hid.dll
%{_libdir}/wine/%{winepedirs}/hidclass.sys
%{_libdir}/wine/%{winepedirs}/hidparse.sys
%{_libdir}/wine/%{winepedirs}/hlink.dll
%{_libdir}/wine/%{winepedirs}/hnetcfg.dll
%{_libdir}/wine/%{winepedirs}/hrtfapo.dll
%{_libdir}/wine/%{winepedirs}/http.sys
%{_libdir}/wine/%{winepedirs}/httpapi.dll
%{_libdir}/wine/%{winepedirs}/hvsimanagementapi.dll
%{_libdir}/wine/%{winepedirs}/ia2comproxy.dll
%{_libdir}/wine/%{winepedirs}/icacls.exe
%{_libdir}/wine/%{winepedirs}/iccvid.dll
%{_libdir}/wine/%{winepedirs}/icinfo.exe
%{_libdir}/wine/%{winepedirs}/icmp.dll
%{_libdir}/wine/%{winepedirs}/icmui.dll
%{_libdir}/wine/%{winepedirs}/icu.dll
%{_libdir}/wine/%{winepedirs}/icuin.dll
%{_libdir}/wine/%{winepedirs}/icuuc.dll
%{_libdir}/wine/%{winepedirs}/ieframe.dll
%{_libdir}/wine/%{winepedirs}/ieproxy.dll
%{_libdir}/wine/%{winepedirs}/iertutil.dll
%{_libdir}/wine/%{winepedirs}/imaadp32.acm
%{_libdir}/wine/%{winepedirs}/imagehlp.dll
%{_libdir}/wine/%{winepedirs}/imm32.dll
%{_libdir}/wine/%{winepedirs}/inetcomm.dll
%{_libdir}/wine/%{winepedirs}/inetcpl.cpl
%{_libdir}/wine/%{winepedirs}/inetmib1.dll
%{_libdir}/wine/%{winepedirs}/infosoft.dll
%{_libdir}/wine/%{winepedirs}/initpki.dll
%{_libdir}/wine/%{winepedirs}/inkobj.dll
%{_libdir}/wine/%{winepedirs}/inseng.dll
%{_libdir}/wine/%{winepedirs}/iphlpapi.dll
%{_libdir}/wine/%{winepedirs}/iprop.dll
%{_libdir}/wine/%{winepedirs}/irprops.cpl
%{_libdir}/wine/%{winepedirs}/ir50_32.dll
%{_libdir}/wine/%{winepedirs}/itircl.dll
%{_libdir}/wine/%{winepedirs}/itss.dll
%{_libdir}/wine/%{winepedirs}/iyuv_32.dll
%{_libdir}/wine/%{winepedirs}/joy.cpl
%{_libdir}/wine/%{winepedirs}/jscript.dll
%{_libdir}/wine/%{winepedirs}/jsproxy.dll
%{_libdir}/wine/%{winesodir}/kerberos.so
%{_libdir}/wine/%{winepedirs}/kerberos.dll
%{_libdir}/wine/%{winepedirs}/kernel32.dll
%{_libdir}/wine/%{winepedirs}/kernelbase.dll
%{_libdir}/wine/%{winepedirs}/ksecdd.sys
%{_libdir}/wine/%{winepedirs}/ksproxy.ax
%{_libdir}/wine/%{winepedirs}/ksuser.dll
%{_libdir}/wine/%{winepedirs}/ktmw32.dll
%{_libdir}/wine/%{winepedirs}/l3codeca.acm
%{_libdir}/wine/%{winepedirs}/l3codecx.ax
%{_libdir}/wine/%{winepedirs}/aero.msstyles
%{_libdir}/wine/%{winepedirs}/loadperf.dll
%{_libdir}/wine/%{winesodir}/localspl.so
%{_libdir}/wine/%{winepedirs}/localspl.dll
%{_libdir}/wine/%{winepedirs}/localui.dll
%{_libdir}/wine/%{winepedirs}/lodctr.exe
%{_libdir}/wine/%{winepedirs}/lz32.dll
%{_libdir}/wine/%{winepedirs}/magnification.dll
%{_libdir}/wine/%{winepedirs}/mapi32.dll
%{_libdir}/wine/%{winepedirs}/mapistub.dll
%{_libdir}/wine/%{winepedirs}/mciavi32.dll
%{_libdir}/wine/%{winepedirs}/mcicda.dll
%{_libdir}/wine/%{winepedirs}/mciqtz32.dll
%{_libdir}/wine/%{winepedirs}/mciseq.dll
%{_libdir}/wine/%{winepedirs}/mciwave.dll
%{_libdir}/wine/%{winepedirs}/mf.dll
%{_libdir}/wine/%{winepedirs}/mf3216.dll
%{_libdir}/wine/%{winepedirs}/mfasfsrcsnk.dll
%{_libdir}/wine/%{winepedirs}/mferror.dll
%{_libdir}/wine/%{winepedirs}/mfh264enc.dll
%{_libdir}/wine/%{winepedirs}/mfmediaengine.dll
%{_libdir}/wine/%{winepedirs}/mfmp4srcsnk.dll
%{_libdir}/wine/%{winepedirs}/mfplat.dll
%{_libdir}/wine/%{winepedirs}/mfplay.dll
%{_libdir}/wine/%{winepedirs}/mfreadwrite.dll
%{_libdir}/wine/%{winepedirs}/mfsrcsnk.dll
%{_libdir}/wine/%{winepedirs}/mfwmaaec.dll
%{_libdir}/wine/%{winepedirs}/mgmtapi.dll
%{_libdir}/wine/%{winepedirs}/midimap.dll
%{_libdir}/wine/%{winepedirs}/mlang.dll
%{_libdir}/wine/%{winepedirs}/mmcndmgr.dll
%{_libdir}/wine/%{winepedirs}/mmdevapi.dll
%{_libdir}/wine/%{winepedirs}/mofcomp.exe
%{_libdir}/wine/%{winepedirs}/mouhid.sys
%{_libdir}/wine/%{winesodir}/mountmgr.so
%{_libdir}/wine/%{winepedirs}/mountmgr.sys
%{_libdir}/wine/%{winepedirs}/mp3dmod.dll
%{_libdir}/wine/%{winepedirs}/mpr.dll
%{_libdir}/wine/%{winepedirs}/mprapi.dll
%{_libdir}/wine/%{winepedirs}/msacm32.dll
%{_libdir}/wine/%{winepedirs}/msacm32.drv
%{_libdir}/wine/%{winepedirs}/msado15.dll
%{_libdir}/wine/%{winepedirs}/msadp32.acm
%{_libdir}/wine/%{winepedirs}/msasn1.dll
%{_libdir}/wine/%{winepedirs}/msauddecmft.dll
%{_libdir}/wine/%{winepedirs}/mscat32.dll
%{_libdir}/wine/%{winepedirs}/mscoree.dll
%{_libdir}/wine/%{winepedirs}/mscorwks.dll
%{_libdir}/wine/%{winepedirs}/msctf.dll
%{_libdir}/wine/%{winepedirs}/msctfmonitor.dll
%{_libdir}/wine/%{winepedirs}/msctfp.dll
%{_libdir}/wine/%{winepedirs}/msdaps.dll
%{_libdir}/wine/%{winepedirs}/msdasql.dll
%{_libdir}/wine/%{winepedirs}/msdelta.dll
%{_libdir}/wine/%{winepedirs}/msdmo.dll
%{_libdir}/wine/%{winepedirs}/msdrm.dll
%{_libdir}/wine/%{winepedirs}/msftedit.dll
%{_libdir}/wine/%{winepedirs}/msg711.acm
%{_libdir}/wine/%{winepedirs}/msgsm32.acm
%{_libdir}/wine/%{winepedirs}/mshtml.dll
%{_libdir}/wine/%{winepedirs}/mshtml.tlb
%{_libdir}/wine/%{winepedirs}/msi.dll
%{_libdir}/wine/%{winepedirs}/msident.dll
%{_libdir}/wine/%{winepedirs}/msimtf.dll
%{_libdir}/wine/%{winepedirs}/msimg32.dll
%{_libdir}/wine/%{winepedirs}/msimsg.dll
%{_libdir}/wine/%{winepedirs}/msinfo32.exe
%{_libdir}/wine/%{winepedirs}/msisip.dll
%{_libdir}/wine/%{winepedirs}/msisys.ocx
%{_libdir}/wine/%{winepedirs}/msls31.dll
%{_libdir}/wine/%{winepedirs}/msmpeg2vdec.dll
%{_libdir}/wine/%{winepedirs}/msnet32.dll
%{_libdir}/wine/%{winepedirs}/mspatcha.dll
%{_libdir}/wine/%{winepedirs}/msports.dll
%{_libdir}/wine/%{winepedirs}/msscript.ocx
%{_libdir}/wine/%{winepedirs}/mssign32.dll
%{_libdir}/wine/%{winepedirs}/mssip32.dll
%{_libdir}/wine/%{winepedirs}/msrle32.dll
%{_libdir}/wine/%{winepedirs}/mstask.dll
%{_libdir}/wine/%{winepedirs}/msttsengine.dll
%{_libdir}/wine/%{winepedirs}/msv1_0.dll
%{_libdir}/wine/%{winesodir}/msv1_0.so
%{_libdir}/wine/%{winepedirs}/msvcirt.dll
%{_libdir}/wine/%{winepedirs}/msvcm80.dll
%{_libdir}/wine/%{winepedirs}/msvcm90.dll
%{_libdir}/wine/%{winepedirs}/msvcp_win.dll
%{_libdir}/wine/%{winepedirs}/msvcp60.dll
%{_libdir}/wine/%{winepedirs}/msvcp70.dll
%{_libdir}/wine/%{winepedirs}/msvcp71.dll
%{_libdir}/wine/%{winepedirs}/msvcp80.dll
%{_libdir}/wine/%{winepedirs}/msvcp90.dll
%{_libdir}/wine/%{winepedirs}/msvcp100.dll
%{_libdir}/wine/%{winepedirs}/msvcp110.dll
%{_libdir}/wine/%{winepedirs}/msvcp120.dll
%{_libdir}/wine/%{winepedirs}/msvcp120_app.dll
%{_libdir}/wine/%{winepedirs}/msvcp140.dll
%{_libdir}/wine/%{winepedirs}/msvcp140_1.dll
%{_libdir}/wine/%{winepedirs}/msvcp140_2.dll
%{_libdir}/wine/%{winepedirs}/msvcp140_atomic_wait.dll
%{_libdir}/wine/%{winepedirs}/msvcp140_codecvt_ids.dll
%{_libdir}/wine/%{winepedirs}/msvcr70.dll
%{_libdir}/wine/%{winepedirs}/msvcr71.dll
%{_libdir}/wine/%{winepedirs}/msvcr80.dll
%{_libdir}/wine/%{winepedirs}/msvcr90.dll
%{_libdir}/wine/%{winepedirs}/msvcr100.dll
%{_libdir}/wine/%{winepedirs}/msvcr110.dll
%{_libdir}/wine/%{winepedirs}/msvcr120.dll
%{_libdir}/wine/%{winepedirs}/msvcr120_app.dll
%{_libdir}/wine/%{winepedirs}/msvcrt.dll
%{_libdir}/wine/%{winepedirs}/msvcrt20.dll
%{_libdir}/wine/%{winepedirs}/msvcrt40.dll
%{_libdir}/wine/%{winepedirs}/msvcrtd.dll
%{_libdir}/wine/%{winepedirs}/msvdsp.dll
%{_libdir}/wine/%{winepedirs}/msvfw32.dll
%{_libdir}/wine/%{winepedirs}/msvidc32.dll
%{_libdir}/wine/%{winepedirs}/msvproc.dll
%{_libdir}/wine/%{winepedirs}/mswsock.dll
%{_libdir}/wine/%{winepedirs}/msxml.dll
%{_libdir}/wine/%{winepedirs}/msxml2.dll
%{_libdir}/wine/%{winepedirs}/msxml3.dll
%{_libdir}/wine/%{winepedirs}/msxml4.dll
%{_libdir}/wine/%{winepedirs}/msxml6.dll
%{_libdir}/wine/%{winepedirs}/mtxdm.dll
%{_libdir}/wine/%{winepedirs}/nddeapi.dll
%{_libdir}/wine/%{winepedirs}/ncrypt.dll
%{_libdir}/wine/%{winepedirs}/ndfapi.dll
%{_libdir}/wine/%{winepedirs}/ndis.sys
%{_libdir}/wine/%{winesodir}/netapi32.so
%{_libdir}/wine/%{winepedirs}/netapi32.dll
%{_libdir}/wine/%{winepedirs}/netcfgx.dll
%{_libdir}/wine/%{winepedirs}/netio.sys
%{_libdir}/wine/%{winepedirs}/netprofm.dll
%{_libdir}/wine/%{winepedirs}/netsh.exe
%{_libdir}/wine/%{winepedirs}/netutils.dll
%{_libdir}/wine/%{winepedirs}/newdev.dll
%{_libdir}/wine/%{winepedirs}/ninput.dll
%{_libdir}/wine/%{winepedirs}/normaliz.dll
%{_libdir}/wine/%{winepedirs}/npmshtml.dll
%{_libdir}/wine/%{winepedirs}/npptools.dll
%{_libdir}/wine/%{winepedirs}/nsi.dll
%{_libdir}/wine/%{winesodir}/nsiproxy.so
%{_libdir}/wine/%{winepedirs}/nsiproxy.sys
%{_libdir}/wine/%{winesodir}/ntdll.so
%{_libdir}/wine/%{winepedirs}/ntdll.dll
%{_libdir}/wine/%{winepedirs}/ntdsapi.dll
%{_libdir}/wine/%{winepedirs}/ntprint.dll
%if 0%{?wine_staging}
#%%{_libdir}/wine/%%{winepedirs}/nvcuda.dll
#%%{_libdir}/wine/%%{winesodir}/nvcuda.dll.so
#%%{_libdir}/wine/%%{winepedirs}/nvcuvid.dll
#%%{_libdir}/wine/%%{winesodir}/nvcuvid.dll.so
%endif
%{_libdir}/wine/%{winepedirs}/objsel.dll
%{_libdir}/wine/%{winepedirs}/odbcad32.exe
%{_libdir}/wine/%{winesodir}/odbc32.so
%{_libdir}/wine/%{winepedirs}/odbc32.dll
%{_libdir}/wine/%{winepedirs}/odbcbcp.dll
%{_libdir}/wine/%{winepedirs}/odbccp32.dll
%{_libdir}/wine/%{winepedirs}/odbccu32.dll
%{_libdir}/wine/%{winepedirs}/ole32.dll
%{_libdir}/wine/%{winepedirs}/oleacc.dll
%{_libdir}/wine/%{winepedirs}/oleaut32.dll
%{_libdir}/wine/%{winepedirs}/olecli32.dll
%{_libdir}/wine/%{winepedirs}/oledb32.dll
%{_libdir}/wine/%{winepedirs}/oledlg.dll
%{_libdir}/wine/%{winepedirs}/olepro32.dll
%{_libdir}/wine/%{winepedirs}/olesvr32.dll
%{_libdir}/wine/%{winepedirs}/olethk32.dll
%{_libdir}/wine/%{winepedirs}/opcservices.dll
%{_libdir}/wine/%{winepedirs}/packager.dll
%{_libdir}/wine/%{winepedirs}/pdh.dll
%{_libdir}/wine/%{winepedirs}/photometadatahandler.dll
%{_libdir}/wine/%{winepedirs}/pidgen.dll
%{_libdir}/wine/%{winepedirs}/powrprof.dll
%{_libdir}/wine/%{winepedirs}/presentationfontcache.exe
%{_libdir}/wine/%{winepedirs}/printui.dll
%{_libdir}/wine/%{winepedirs}/prntvpt.dll
%{_libdir}/wine/%{winepedirs}/profapi.dll
%{_libdir}/wine/%{winepedirs}/propsys.dll
%{_libdir}/wine/%{winepedirs}/psapi.dll
%{_libdir}/wine/%{winepedirs}/pstorec.dll
%{_libdir}/wine/%{winepedirs}/pwrshplugin.dll
%{_libdir}/wine/%{winepedirs}/qasf.dll
%{_libdir}/wine/%{winepedirs}/qcap.dll
%{_libdir}/wine/%{winesodir}/qcap.so
%{_libdir}/wine/%{winepedirs}/qdvd.dll
%{_libdir}/wine/%{winepedirs}/qedit.dll
%{_libdir}/wine/%{winepedirs}/qmgr.dll
%{_libdir}/wine/%{winepedirs}/qmgrprxy.dll
%{_libdir}/wine/%{winepedirs}/quartz.dll
%{_libdir}/wine/%{winepedirs}/query.dll
%{_libdir}/wine/%{winepedirs}/qwave.dll
%{_libdir}/wine/%{winepedirs}/rasapi32.dll
%{_libdir}/wine/%{winepedirs}/rasdlg.dll
%{_libdir}/wine/%{winepedirs}/regapi.dll
%{_libdir}/wine/%{winepedirs}/regini.exe
%{_libdir}/wine/%{winepedirs}/resampledmo.dll
%{_libdir}/wine/%{winepedirs}/resutils.dll
%{_libdir}/wine/%{winepedirs}/riched20.dll
%{_libdir}/wine/%{winepedirs}/riched32.dll
%{_libdir}/wine/%{winepedirs}/robocopy.exe
%{_libdir}/wine/%{winepedirs}/rometadata.dll
%{_libdir}/wine/%{winepedirs}/rpcrt4.dll
%{_libdir}/wine/%{winepedirs}/rsabase.dll
%{_libdir}/wine/%{winepedirs}/rsaenh.dll
%{_libdir}/wine/%{winepedirs}/rstrtmgr.dll
%{_libdir}/wine/%{winepedirs}/rtscom.dll
%{_libdir}/wine/%{winepedirs}/rtutils.dll
%{_libdir}/wine/%{winepedirs}/rtworkq.dll
%{_libdir}/wine/%{winepedirs}/samlib.dll
%{_libdir}/wine/%{winepedirs}/sapi.dll
%{_libdir}/wine/%{winepedirs}/sas.dll
%{_libdir}/wine/%{winepedirs}/sc.exe
%{_libdir}/wine/%{winepedirs}/scarddlg.dll
%{_libdir}/wine/%{winepedirs}/scardsvr.dll
%{_libdir}/wine/%{winepedirs}/sccbase.dll
%{_libdir}/wine/%{winepedirs}/schannel.dll
%{_libdir}/wine/%{winepedirs}/scrobj.dll
%{_libdir}/wine/%{winepedirs}/scrrun.dll
%{_libdir}/wine/%{winepedirs}/scsiport.sys
%{_libdir}/wine/%{winepedirs}/sechost.dll
%{_libdir}/wine/%{winepedirs}/secur32.dll
%{_libdir}/wine/%{winesodir}/secur32.so
%{_libdir}/wine/%{winepedirs}/sensapi.dll
%{_libdir}/wine/%{winepedirs}/serialui.dll
%{_libdir}/wine/%{winepedirs}/setupapi.dll
%{_libdir}/wine/%{winepedirs}/sfc_os.dll
%{_libdir}/wine/%{winepedirs}/shcore.dll
%{_libdir}/wine/%{winepedirs}/shdoclc.dll
%{_libdir}/wine/%{winepedirs}/shdocvw.dll
%{_libdir}/wine/%{winepedirs}/schedsvc.dll
%{_libdir}/wine/%{winepedirs}/shell32.dll
%{_libdir}/wine/%{winepedirs}/shfolder.dll
%{_libdir}/wine/%{winepedirs}/shlwapi.dll
%{_libdir}/wine/%{winepedirs}/shutdown.exe
%{_libdir}/wine/%{winepedirs}/slbcsp.dll
%{_libdir}/wine/%{winepedirs}/slc.dll
%{_libdir}/wine/%{winepedirs}/snmpapi.dll
%{_libdir}/wine/%{winepedirs}/softpub.dll
%{_libdir}/wine/%{winepedirs}/sort.exe
%{_libdir}/wine/%{winepedirs}/spoolsv.exe
%{_libdir}/wine/%{winepedirs}/sppc.dll
%{_libdir}/wine/%{winepedirs}/srclient.dll
%{_libdir}/wine/%{winepedirs}/srvcli.dll
%{_libdir}/wine/%{winepedirs}/srvsvc.dll
%{_libdir}/wine/%{winepedirs}/sspicli.dll
%{_libdir}/wine/%{winepedirs}/stdole2.tlb
%{_libdir}/wine/%{winepedirs}/stdole32.tlb
%{_libdir}/wine/%{winepedirs}/sti.dll
%{_libdir}/wine/%{winepedirs}/strmdll.dll
%{_libdir}/wine/%{winepedirs}/subst.exe
%{_libdir}/wine/%{winepedirs}/svchost.exe
%{_libdir}/wine/%{winepedirs}/svrapi.dll
%{_libdir}/wine/%{winepedirs}/sxs.dll
%{_libdir}/wine/%{winepedirs}/systeminfo.exe
%{_libdir}/wine/%{winepedirs}/t2embed.dll
%{_libdir}/wine/%{winepedirs}/tapi32.dll
%{_libdir}/wine/%{winepedirs}/taskkill.exe
%{_libdir}/wine/%{winepedirs}/taskschd.dll
%{_libdir}/wine/%{winepedirs}/tbs.dll
%{_libdir}/wine/%{winepedirs}/tdh.dll
%{_libdir}/wine/%{winepedirs}/tdi.sys
%{_libdir}/wine/%{winepedirs}/threadpoolwinrt.dll
%{_libdir}/wine/%{winepedirs}/thumbcache.dll
%{_libdir}/wine/%{winepedirs}/tiptsf.dll
%{_libdir}/wine/%{winepedirs}/traffic.dll
%{_libdir}/wine/%{winepedirs}/twaindsm.dll
%{_libdir}/wine/%{winepedirs}/twinapi.appcore.dll
%{_libdir}/wine/%{winepedirs}/tzres.dll
%{_libdir}/wine/%{winepedirs}/ucrtbase.dll
%{_libdir}/wine/%{winepedirs}/uianimation.dll
%{_libdir}/wine/%{winepedirs}/uiautomationcore.dll
%{_libdir}/wine/%{winepedirs}/uiribbon.dll
%{_libdir}/wine/%{winepedirs}/unicows.dll
%{_libdir}/wine/%{winepedirs}/unlodctr.exe
%{_libdir}/wine/%{winepedirs}/updspapi.dll
%{_libdir}/wine/%{winepedirs}/url.dll
%{_libdir}/wine/%{winepedirs}/urlmon.dll
%{_libdir}/wine/%{winepedirs}/usbd.sys
%{_libdir}/wine/%{winepedirs}/user32.dll
%{_libdir}/wine/%{winepedirs}/usp10.dll
%{_libdir}/wine/%{winepedirs}/utildll.dll
%{_libdir}/wine/%{winepedirs}/uxtheme.dll
%{_libdir}/wine/%{winepedirs}/userenv.dll
%{_libdir}/wine/%{winepedirs}/vbscript.dll
%{_libdir}/wine/%{winepedirs}/vccorlib140.dll
%{_libdir}/wine/%{winepedirs}/vcomp.dll
%{_libdir}/wine/%{winepedirs}/vcomp90.dll
%{_libdir}/wine/%{winepedirs}/vcomp100.dll
%{_libdir}/wine/%{winepedirs}/vcomp110.dll
%{_libdir}/wine/%{winepedirs}/vcomp120.dll
%{_libdir}/wine/%{winepedirs}/vcomp140.dll
%{_libdir}/wine/%{winepedirs}/vcruntime140.dll
%ifarch x86_64 aarch64
%{_libdir}/wine/%{winepedirs}/vcruntime140_1.dll
%endif
%{_libdir}/wine/%{winepedirs}/vdmdbg.dll
%{_libdir}/wine/%{winepedirs}/version.dll
%{_libdir}/wine/%{winepedirs}/vga.dll
%{_libdir}/wine/%{winepedirs}/vidreszr.dll
%{_libdir}/wine/%{winepedirs}/virtdisk.dll
%{_libdir}/wine/%{winepedirs}/vssapi.dll
%{_libdir}/wine/%{winepedirs}/vulkan-1.dll
%{_libdir}/wine/%{winepedirs}/wbemdisp.dll
%{_libdir}/wine/%{winepedirs}/wbemprox.dll
%{_libdir}/wine/%{winepedirs}/wdscore.dll
%{_libdir}/wine/%{winepedirs}/webservices.dll
%{_libdir}/wine/%{winepedirs}/websocket.dll
%{_libdir}/wine/%{winepedirs}/wer.dll
%{_libdir}/wine/%{winepedirs}/wevtapi.dll
%{_libdir}/wine/%{winepedirs}/wevtsvc.dll
%{_libdir}/wine/%{winepedirs}/wiaservc.dll
%{_libdir}/wine/%{winepedirs}/wimgapi.dll
%if 0%{?wine_staging}
%{_libdir}/wine/%{winepedirs}/win32k.sys
%endif
%{_libdir}/wine/%{winepedirs}/win32u.dll
%{_libdir}/wine/%{winepedirs}/winbio.dll
%{_libdir}/wine/%{winepedirs}/winbrand.dll
%{_libdir}/wine/%{winepedirs}/windows.applicationmodel.dll
%{_libdir}/wine/%{winepedirs}/windows.devices.bluetooth.dll
%{_libdir}/wine/%{winepedirs}/windows.devices.enumeration.dll
%{_libdir}/wine/%{winepedirs}/windows.devices.radios.dll
%{_libdir}/wine/%{winepedirs}/windows.devices.usb.dll
%{_libdir}/wine/%{winepedirs}/windows.gaming.ui.gamebar.dll
%{_libdir}/wine/%{winepedirs}/windows.gaming.input.dll
%{_libdir}/wine/%{winepedirs}/windows.globalization.dll
%{_libdir}/wine/%{winepedirs}/windows.graphics.dll
%{_libdir}/wine/%{winepedirs}/windows.media.dll
%{_libdir}/wine/%{winepedirs}/windows.media.devices.dll
%{_libdir}/wine/%{winepedirs}/windows.media.mediacontrol.dll
%{_libdir}/wine/%{winepedirs}/windows.media.playback.backgroundmediaplayer.dll
%{_libdir}/wine/%{winepedirs}/windows.media.playback.mediaplayer.dll
%{_libdir}/wine/%{winepedirs}/windows.media.speech.dll
%{_libdir}/wine/%{winepedirs}/windows.networking.connectivity.dll
%{_libdir}/wine/%{winepedirs}/windows.networking.dll
%{_libdir}/wine/%{winepedirs}/windows.networking.hostname.dll
%{_libdir}/wine/%{winepedirs}/windows.perception.stub.dll
%{_libdir}/wine/%{winepedirs}/windows.security.authentication.onlineid.dll
%{_libdir}/wine/%{winepedirs}/windows.security.credentials.ui.userconsentverifier.dll
%{_libdir}/wine/%{winepedirs}/windows.storage.dll
%{_libdir}/wine/%{winepedirs}/windows.storage.applicationdata.dll
%{_libdir}/wine/%{winepedirs}/windows.system.profile.systemid.dll
%{_libdir}/wine/%{winepedirs}/windows.system.profile.systemmanufacturers.dll
%{_libdir}/wine/%{winepedirs}/windows.ui.dll
%{_libdir}/wine/%{winepedirs}/windows.ui.core.textinput.dll
%{_libdir}/wine/%{winepedirs}/windows.ui.xaml.dll
%{_libdir}/wine/%{winepedirs}/windows.web.dll
%{_libdir}/wine/%{winepedirs}/windowscodecs.dll
%{_libdir}/wine/%{winepedirs}/windowscodecsext.dll
%{_libdir}/wine/%{winesodir}/wine
%{_libdir}/wine/%{winesodir}/wine-preloader
%{_libdir}/wine/%{winesodir}/winebth.so
%{_libdir}/wine/%{winepedirs}/winebth.sys
%{_libdir}/wine/%{winepedirs}/winebus.sys
%{_libdir}/wine/%{winepedirs}/winedmo.dll
%{_libdir}/wine/%{winesodir}/winedmo.so
%{_libdir}/wine/%{winesodir}/winegstreamer.so
%{_libdir}/wine/%{winepedirs}/winegstreamer.dll
%{_libdir}/wine/%{winepedirs}/winehid.sys
%{_libdir}/wine/%{winepedirs}/winemapi.dll
%{_libdir}/wine/%{winepedirs}/wineusb.sys
%{_libdir}/wine/%{winesodir}/wineusb.so
%{_libdir}/wine/%{winesodir}/winevulkan.so
%{_libdir}/wine/%{winepedirs}/winevulkan.dll
%if 0%{?wine_staging}
%{_libdir}/wine/%{winepedirs}/winewayland.drv
%{_libdir}/wine/%{winesodir}/winewayland.so
%endif
%{_libdir}/wine/%{winepedirs}/winex11.drv
%{_libdir}/wine/%{winesodir}/winex11.so
%{_libdir}/wine/%{winepedirs}/wing32.dll
%{_libdir}/wine/%{winepedirs}/winhttp.dll
%{_libdir}/wine/%{winepedirs}/wininet.dll
%{_libdir}/wine/%{winepedirs}/winmm.dll
%{_libdir}/wine/%{winepedirs}/winnls32.dll
%{_libdir}/wine/%{winepedirs}/winprint.dll
%{_libdir}/wine/%{winepedirs}/winspool.drv
%{_libdir}/wine/%{winesodir}/winspool.so
%{_libdir}/wine/%{winepedirs}/winsqlite3.dll
%{_libdir}/wine/%{winepedirs}/winsta.dll
%{_libdir}/wine/%{winepedirs}/wintypes.dll
%{_libdir}/wine/%{winepedirs}/wldp.dll
%{_libdir}/wine/%{winepedirs}/wmadmod.dll
%{_libdir}/wine/%{winepedirs}/wmasf.dll
%{_libdir}/wine/%{winepedirs}/wmi.dll
%{_libdir}/wine/%{winepedirs}/wmic.exe
%{_libdir}/wine/%{winepedirs}/wmilib.sys
%{_libdir}/wine/%{winepedirs}/wminet_utils.dll
%{_libdir}/wine/%{winepedirs}/wmiutils.dll
%{_libdir}/wine/%{winepedirs}/wmp.dll
%{_libdir}/wine/%{winepedirs}/wmvcore.dll
%{_libdir}/wine/%{winepedirs}/wmvdecod.dll
%{_libdir}/wine/%{winepedirs}/spoolss.dll
%{_libdir}/wine/%{winesodir}/win32u.so
%{_libdir}/wine/%{winesodir}/winebus.so
%{_libdir}/wine/%{winepedirs}/winexinput.sys
%{_libdir}/wine/%{winepedirs}/wintab32.dll
%{_libdir}/wine/%{winepedirs}/wintrust.dll
%{_libdir}/wine/%{winepedirs}/winusb.dll
%{_libdir}/wine/%{winepedirs}/wkscli.dll
%{_libdir}/wine/%{winepedirs}/wlanapi.dll
%{_libdir}/wine/%{winepedirs}/wlanui.dll
%{_libdir}/wine/%{winepedirs}/wmphoto.dll
%{_libdir}/wine/%{winepedirs}/wnaspi32.dll
%{_libdir}/wine/%{winepedirs}/wofutil.dll
%ifarch x86_64 aarch64
%{_libdir}/wine/%{winepedirs}/wow64.dll
%{_libdir}/wine/%{winepedirs}/wow64win.dll
%endif
%ifarch x86_64
%{_libdir}/wine/%{winepedirs}/wow64cpu.dll
%endif
%{_libdir}/wine/%{winepedirs}/wpc.dll
%{_libdir}/wine/%{winepedirs}/wpcap.dll
%{_libdir}/wine/%{winepedirs}/wpnapps.dll
%{_libdir}/wine/%{winesodir}/wpcap.so
%{_libdir}/wine/%{winepedirs}/ws2_32.dll
%{_libdir}/wine/%{winesodir}/ws2_32.so
%{_libdir}/wine/%{winepedirs}/wsdapi.dll
%{_libdir}/wine/%{winepedirs}/wshom.ocx
%{_libdir}/wine/%{winepedirs}/wsnmp32.dll
%{_libdir}/wine/%{winepedirs}/wsock32.dll
%{_libdir}/wine/%{winepedirs}/wtsapi32.dll
%{_libdir}/wine/%{winepedirs}/wuapi.dll
%{_libdir}/wine/%{winepedirs}/wuaueng.dll
%{_libdir}/wine/%{winepedirs}/wuauserv.exe
%{_libdir}/wine/%{winepedirs}/security.dll
%{_libdir}/wine/%{winepedirs}/sfc.dll
%{_libdir}/wine/%{winepedirs}/wineps.drv
%{_libdir}/wine/%{winesodir}/wineps.so
%ghost %{_libdir}/wine/i386-windows/d3d8.dll
%{_libdir}/wine/i386-windows/wine-d3d8.dll
%{_libdir}/wine/%{winepedirs}/d3d8thk.dll
%ghost %{_libdir}/wine/%{winepedirs}/d3d9.dll
%{_libdir}/wine/%{winepedirs}/wine-d3d9.dll
%{_libdir}/wine/%{winesodir}/opengl32.so
%{_libdir}/wine/%{winepedirs}/opengl32.dll
%{_libdir}/wine/%{winepedirs}/wined3d.dll
%{_libdir}/wine/%{winesodir}/wined3d.so
%{_libdir}/wine/%{winepedirs}/dnsapi.dll
%{_libdir}/wine/%{winesodir}/dnsapi.so
%{_libdir}/wine/%{winepedirs}/iexplore.exe
%{_libdir}/wine/%{winepedirs}/x3daudio1_0.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_1.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_2.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_3.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_4.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_5.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_6.dll
%{_libdir}/wine/%{winepedirs}/x3daudio1_7.dll
%{_libdir}/wine/%{winepedirs}/xactengine2_0.dll
%{_libdir}/wine/%{winepedirs}/xactengine2_4.dll
%{_libdir}/wine/%{winepedirs}/xactengine2_7.dll
%{_libdir}/wine/%{winepedirs}/xactengine2_9.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_0.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_1.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_2.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_3.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_4.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_5.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_6.dll
%{_libdir}/wine/%{winepedirs}/xactengine3_7.dll
%{_libdir}/wine/%{winepedirs}/xapofx1_1.dll
%{_libdir}/wine/%{winepedirs}/xapofx1_2.dll
%{_libdir}/wine/%{winepedirs}/xapofx1_3.dll
%{_libdir}/wine/%{winepedirs}/xapofx1_4.dll
%{_libdir}/wine/%{winepedirs}/xapofx1_5.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_0.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_1.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_2.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_3.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_4.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_5.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_6.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_7.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_8.dll
%{_libdir}/wine/%{winepedirs}/xaudio2_9.dll
%{_libdir}/wine/%{winepedirs}/xcopy.exe
%{_libdir}/wine/%{winepedirs}/xinput1_1.dll
%{_libdir}/wine/%{winepedirs}/xinput1_2.dll
%{_libdir}/wine/%{winepedirs}/xinput1_3.dll
%{_libdir}/wine/%{winepedirs}/xinput1_4.dll
%{_libdir}/wine/%{winepedirs}/xinput9_1_0.dll
%{_libdir}/wine/%{winepedirs}/xinputuap.dll
%{_libdir}/wine/%{winepedirs}/xmllite.dll
%{_libdir}/wine/%{winepedirs}/xolehlp.dll
%{_libdir}/wine/%{winepedirs}/xpsprint.dll
%{_libdir}/wine/%{winepedirs}/xpssvcs.dll

%if 0%{?wine_staging}
%ifarch x86_64 aarch64
#%%{_libdir}/wine/%%{winepedirs}/nvapi64.dll
#%%{_libdir}/wine/%%{winepedirs}/nvencodeapi64.dll
#%%{_libdir}/wine/%%{winesodir}/nvencodeapi64.dll.so
%else
#%%{_libdir}/wine/%%{winepedirs}/nvapi.dll
#%%{_libdir}/wine/%%{winepedirs}/nvencodeapi.dll
#%%{_libdir}/wine/%%{winesodir}/nvencodeapi.dll.so
%endif
%endif

# 16 bit and other non 64bit stuff
%ifnarch x86_64 aarch64
%{_libdir}/wine/%{winepedirs}/winevdm.exe
%{_libdir}/wine/%{winepedirs}/ifsmgr.vxd
%{_libdir}/wine/%{winepedirs}/mmdevldr.vxd
%{_libdir}/wine/%{winepedirs}/monodebg.vxd
%{_libdir}/wine/%{winepedirs}/rundll.exe16
%{_libdir}/wine/%{winepedirs}/vdhcp.vxd
%{_libdir}/wine/%{winepedirs}/user.exe16
%{_libdir}/wine/%{winepedirs}/vmm.vxd
%{_libdir}/wine/%{winepedirs}/vnbt.vxd
%{_libdir}/wine/%{winepedirs}/vnetbios.vxd
%{_libdir}/wine/%{winepedirs}/vtdapi.vxd
%{_libdir}/wine/%{winepedirs}/vwin32.vxd
%{_libdir}/wine/%{winepedirs}/w32skrnl.dll
%{_libdir}/wine/%{winepedirs}/avifile.dll16
%{_libdir}/wine/%{winepedirs}/comm.drv16
%{_libdir}/wine/%{winepedirs}/commdlg.dll16
%{_libdir}/wine/%{winepedirs}/compobj.dll16
%{_libdir}/wine/%{winepedirs}/ctl3d.dll16
%{_libdir}/wine/%{winepedirs}/ctl3dv2.dll16
%{_libdir}/wine/%{winepedirs}/ddeml.dll16
%{_libdir}/wine/%{winepedirs}/dispdib.dll16
%{_libdir}/wine/%{winepedirs}/display.drv16
%{_libdir}/wine/%{winepedirs}/gdi.exe16
%{_libdir}/wine/%{winepedirs}/imm.dll16
%{_libdir}/wine/%{winepedirs}/krnl386.exe16
%{_libdir}/wine/%{winepedirs}/keyboard.drv16
%{_libdir}/wine/%{winepedirs}/lzexpand.dll16
%{_libdir}/wine/%{winepedirs}/mmsystem.dll16
%{_libdir}/wine/%{winepedirs}/mouse.drv16
%{_libdir}/wine/%{winepedirs}/msacm.dll16
%{_libdir}/wine/%{winepedirs}/msvideo.dll16
%{_libdir}/wine/%{winepedirs}/ole2.dll16
%{_libdir}/wine/%{winepedirs}/ole2conv.dll16
%{_libdir}/wine/%{winepedirs}/ole2disp.dll16
%{_libdir}/wine/%{winepedirs}/ole2nls.dll16
%{_libdir}/wine/%{winepedirs}/ole2prox.dll16
%{_libdir}/wine/%{winepedirs}/ole2thk.dll16
%{_libdir}/wine/%{winepedirs}/olecli.dll16
%{_libdir}/wine/%{winepedirs}/olesvr.dll16
%{_libdir}/wine/%{winepedirs}/rasapi16.dll16
%{_libdir}/wine/%{winepedirs}/setupx.dll16
%{_libdir}/wine/%{winepedirs}/shell.dll16
%{_libdir}/wine/%{winepedirs}/sound.drv16
%{_libdir}/wine/%{winepedirs}/storage.dll16
%{_libdir}/wine/%{winepedirs}/stress.dll16
%{_libdir}/wine/%{winepedirs}/system.drv16
%{_libdir}/wine/%{winepedirs}/toolhelp.dll16
%{_libdir}/wine/%{winepedirs}/twain.dll16
%{_libdir}/wine/%{winepedirs}/typelib.dll16
%{_libdir}/wine/%{winepedirs}/ver.dll16
%{_libdir}/wine/%{winepedirs}/w32sys.dll16
%{_libdir}/wine/%{winepedirs}/win32s16.dll16
%{_libdir}/wine/%{winepedirs}/win87em.dll16
%{_libdir}/wine/%{winepedirs}/winaspi.dll16
%{_libdir}/wine/%{winepedirs}/windebug.dll16
%{_libdir}/wine/%{winepedirs}/wineps16.drv16
%{_libdir}/wine/%{winepedirs}/wing.dll16
%{_libdir}/wine/%{winepedirs}/winhelp.exe16
%{_libdir}/wine/%{winepedirs}/winnls.dll16
%{_libdir}/wine/%{winepedirs}/winoldap.mod16
%{_libdir}/wine/%{winepedirs}/winsock.dll16
%{_libdir}/wine/%{winepedirs}/wintab.dll16
%{_libdir}/wine/%{winepedirs}/wow32.dll
%endif
%if %[ %{__isa_bits} == 64 && %{with new_wow64} ]
%{_libdir}/wine/i386-windows/winevdm.exe
%{_libdir}/wine/i386-windows/ifsmgr.vxd
%{_libdir}/wine/i386-windows/mmdevldr.vxd
%{_libdir}/wine/i386-windows/monodebg.vxd
%{_libdir}/wine/i386-windows/rundll.exe16
%{_libdir}/wine/i386-windows/vdhcp.vxd
%{_libdir}/wine/i386-windows/user.exe16
%{_libdir}/wine/i386-windows/vmm.vxd
%{_libdir}/wine/i386-windows/vnbt.vxd
%{_libdir}/wine/i386-windows/vnetbios.vxd
%{_libdir}/wine/i386-windows/vtdapi.vxd
%{_libdir}/wine/i386-windows/vwin32.vxd
%{_libdir}/wine/i386-windows/w32skrnl.dll
%{_libdir}/wine/i386-windows/avifile.dll16
%{_libdir}/wine/i386-windows/comm.drv16
%{_libdir}/wine/i386-windows/commdlg.dll16
%{_libdir}/wine/i386-windows/compobj.dll16
%{_libdir}/wine/i386-windows/ctl3d.dll16
%{_libdir}/wine/i386-windows/ctl3dv2.dll16
%{_libdir}/wine/i386-windows/ddeml.dll16
%{_libdir}/wine/i386-windows/dispdib.dll16
%{_libdir}/wine/i386-windows/display.drv16
%{_libdir}/wine/i386-windows/gdi.exe16
%{_libdir}/wine/i386-windows/imm.dll16
%{_libdir}/wine/i386-windows/krnl386.exe16
%{_libdir}/wine/i386-windows/keyboard.drv16
%{_libdir}/wine/i386-windows/lzexpand.dll16
%{_libdir}/wine/i386-windows/mmsystem.dll16
%{_libdir}/wine/i386-windows/mouse.drv16
%{_libdir}/wine/i386-windows/msacm.dll16
%{_libdir}/wine/i386-windows/msvideo.dll16
%{_libdir}/wine/i386-windows/ole2.dll16
%{_libdir}/wine/i386-windows/ole2conv.dll16
%{_libdir}/wine/i386-windows/ole2disp.dll16
%{_libdir}/wine/i386-windows/ole2nls.dll16
%{_libdir}/wine/i386-windows/ole2prox.dll16
%{_libdir}/wine/i386-windows/ole2thk.dll16
%{_libdir}/wine/i386-windows/olecli.dll16
%{_libdir}/wine/i386-windows/olesvr.dll16
%{_libdir}/wine/i386-windows/rasapi16.dll16
%{_libdir}/wine/i386-windows/setupx.dll16
%{_libdir}/wine/i386-windows/shell.dll16
%{_libdir}/wine/i386-windows/sound.drv16
%{_libdir}/wine/i386-windows/storage.dll16
%{_libdir}/wine/i386-windows/stress.dll16
%{_libdir}/wine/i386-windows/system.drv16
%{_libdir}/wine/i386-windows/toolhelp.dll16
%{_libdir}/wine/i386-windows/twain.dll16
%{_libdir}/wine/i386-windows/typelib.dll16
%{_libdir}/wine/i386-windows/ver.dll16
%{_libdir}/wine/i386-windows/w32sys.dll16
%{_libdir}/wine/i386-windows/win32s16.dll16
%{_libdir}/wine/i386-windows/win87em.dll16
%{_libdir}/wine/i386-windows/winaspi.dll16
%{_libdir}/wine/i386-windows/windebug.dll16
%{_libdir}/wine/i386-windows/wineps16.drv16
%{_libdir}/wine/i386-windows/wing.dll16
%{_libdir}/wine/i386-windows/winhelp.exe16
%{_libdir}/wine/i386-windows/winnls.dll16
%{_libdir}/wine/i386-windows/winoldap.mod16
%{_libdir}/wine/i386-windows/winsock.dll16
%{_libdir}/wine/i386-windows/wintab.dll16
%{_libdir}/wine/i386-windows/wow32.dll
%endif

%files filesystem
%license COPYING.LIB
%dir %{_datadir}/wine
%dir %{_datadir}/wine/gecko
%dir %{_datadir}/wine/mono
%dir %{_datadir}/wine/fonts
%{_datadir}/wine/wine.inf
%{_datadir}/wine/nls/

%files common
%{_bindir}/notepad
%{_bindir}/winedbg
%{_bindir}/winefile
%{_bindir}/winemine
%{_bindir}/winemaker
%{_bindir}/winepath
%{_bindir}/msiexec
%{_bindir}/regedit
%{_bindir}/regsvr32
%{_bindir}/wineboot
%{_bindir}/wineconsole
%{_bindir}/winecfg
%{_datadir}/wine/winmd/
%{_mandir}/man1/wine.1*
%{_mandir}/man1/wineserver.1*
%{_mandir}/man1/msiexec.1*
%{_mandir}/man1/notepad.1*
%{_mandir}/man1/regedit.1*
%{_mandir}/man1/regsvr32.1*
%{_mandir}/man1/wineboot.1*
%{_mandir}/man1/winecfg.1*
%{_mandir}/man1/wineconsole.1*
%{_mandir}/man1/winefile.1*
%{_mandir}/man1/winemine.1*
%{_mandir}/man1/winepath.1*
%lang(de) %{_mandir}/de.UTF-8/man1/wine.1*
%lang(de) %{_mandir}/de.UTF-8/man1/wineserver.1*
%lang(fr) %{_mandir}/fr.UTF-8/man1/wine.1*
%lang(fr) %{_mandir}/fr.UTF-8/man1/wineserver.1*
%lang(pl) %{_mandir}/pl.UTF-8/man1/wine.1*

%files winefonts
# meta package

%if 0%{?wine_staging}
%files arial-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/arial*
%endif
#0%%{?wine_staging}

%files courier-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/cou*

%files fixedsys-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/*vgafix.fon

%files system-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/cvgasys.fon
%{_datadir}/wine/fonts/hvgasys.fon
%{_datadir}/wine/fonts/jvgasys.fon
%{_datadir}/wine/fonts/svgasys.fon
%{_datadir}/wine/fonts/vgas1255.fon
%{_datadir}/wine/fonts/vgas1256.fon
%{_datadir}/wine/fonts/vgas1257.fon
%{_datadir}/wine/fonts/vgas874.fon
%{_datadir}/wine/fonts/vgasys.fon
%{_datadir}/wine/fonts/vgasyse.fon
%{_datadir}/wine/fonts/vgasysg.fon
%{_datadir}/wine/fonts/vgasysr.fon
%{_datadir}/wine/fonts/vgasyst.fon

%files small-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/sma*
%{_datadir}/wine/fonts/jsma*

%files marlett-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/marlett.ttf

%files ms-sans-serif-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/sse*
%if 0%{?wine_staging}
%{_datadir}/wine/fonts/msyh.ttf
%endif

%files tahoma-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/tahoma*ttf

%files tahoma-fonts-system
%doc README-tahoma
%{_datadir}/fonts/wine-tahoma-fonts
%{_fontconfig_confdir}/20-wine-tahoma*conf
%{_fontconfig_templatedir}/20-wine-tahoma*conf

%if 0%{?wine_staging}
%files times-new-roman-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/times.ttf

%files times-new-roman-fonts-system
%{_datadir}/fonts/wine-times-new-roman-fonts
%endif

%files symbol-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/symbol.ttf

%files webdings-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/webdings.ttf

%files wingdings-winefonts
%license COPYING.LIB
%{_datadir}/wine/fonts/wingding.ttf

%files wingdings-fonts-system
%{_datadir}/fonts/wine-wingdings-fonts

%files desktop
%{_datadir}/applications/wine-notepad.desktop
%{_datadir}/applications/wine-winefile.desktop
%{_datadir}/applications/wine-winemine.desktop
%{_datadir}/applications/wine-mime-msi.desktop
%{_datadir}/applications/wine.desktop
%{_datadir}/applications/wine-regedit.desktop
%{_datadir}/applications/wine-uninstaller.desktop
%{_datadir}/applications/wine-winecfg.desktop
%{_datadir}/applications/wine-wineboot.desktop
%{_datadir}/applications/wine-winhelp.desktop
%{_datadir}/applications/wine-wordpad.desktop
%{_datadir}/applications/wine-oleview.desktop
%{_datadir}/desktop-directories/Wine.directory
%config %{_sysconfdir}/xdg/menus/applications-merged/wine.menu
%{_metainfodir}/%{name}.appdata.xml
%{_datadir}/icons/hicolor/scalable/apps/*svg

%files ntsync-autoload
%{_modulesloaddir}/ntsync.conf

%files systemd
%config %{_binfmtdir}/wine.conf

# ldap subpackage
%files ldap
%{_libdir}/wine/%{winepedirs}/wldap32.dll

# cms subpackage
%files cms
%{_libdir}/wine/%{winepedirs}/mscms.dll

# smartcard subpackage
%files smartcard
%{_libdir}/wine/%{winesodir}/winscard.so
%{_libdir}/wine/%{winepedirs}/winscard.dll

# twain subpackage
%files twain
%{_libdir}/wine/%{winepedirs}/twain_32.dll
%{_libdir}/wine/%{winepedirs}/sane.ds
%{_libdir}/wine/%{winesodir}/sane.so

%files devel
%{_bindir}/function_grep.pl
%{_bindir}/widl
%{_bindir}/winebuild
%{_bindir}/winecpp
%{_bindir}/winedump
%{_bindir}/wineg++
%{_bindir}/winegcc
%{_bindir}/winemaker
%{_bindir}/wmc
%{_bindir}/wrc
%{_mandir}/man1/widl.1*
%{_mandir}/man1/winebuild.1*
%{_mandir}/man1/winecpp.1*
%{_mandir}/man1/winedump.1*
%{_mandir}/man1/winegcc.1*
%{_mandir}/man1/winemaker.1*
%{_mandir}/man1/wmc.1*
%{_mandir}/man1/wrc.1*
%{_mandir}/man1/winedbg.1*
%{_mandir}/man1/wineg++.1*
%lang(de) %{_mandir}/de.UTF-8/man1/winemaker.1*
%lang(fr) %{_mandir}/fr.UTF-8/man1/winemaker.1*
%attr(0755, root, root) %dir %{_includedir}/wine
%{_includedir}/wine/*
%ifarch %{ix86} x86_64 aarch64
%{_libdir}/wine/%{winepedirs}/*.a
%endif
%ifarch %{ix86} x86_64
%{_libdir}/wine/%{winesodir}/*.a
%endif


%files pulseaudio
%{_libdir}/wine/%{winesodir}/winepulse.so

%files alsa
%{_libdir}/wine/%{winesodir}/winealsa.so

%if 0%{?opencl}
%files opencl
%{_libdir}/wine/%{winepedirs}/opencl.dll
%{_libdir}/wine/%{winesodir}/opencl.so
%endif

%changelog
* Tue Dec 01 2026 Lachlan Marie <lchlnm@pm.me> - 11.23^2.git.23d161d-ec.40
- Update to commit 23d161d8c6b7b26ffa23666956bace3adc677976
- Update staging to 790f9f23a07af3611cff8f7fb7d2356c3379e6af

* Sat Nov 28 2026 Lachlan Marie <lchlnm@pm.me> - 11.23^1.git.6a4bd25-ec.40
- Update staging to 9fbb624cd3dccb18237d7069a3ddb638aadaaa73

* Sat Nov 28 2026 Lachlan Marie <lchlnm@pm.me> - 11.23^0.git.6a4bd25-ec.40
- Update to 11.23

* Fri Nov 27 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^9.git.ecca8e7-ec.40
- Update staging to 897f9d7567f0d34b4228d76523d1d7992b23ae3c

* Fri Nov 27 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^8.git.ecca8e7-ec.40
- Update to commit ecca8e75524b446d07b9a25a79e32cd9df7dd2aa
- Update staging to 29c62ebeda193f7fc2fe54d585ab27686fca5d7a

* Thu Nov 26 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^7.git.a794704-ec.40
- Rebase popup-owner-hint patch

* Wed Nov 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^7.git.a794704-ec.39
- Update to commit a79470449d0388ed3b5ff7975a4cefd6a3d80a2a
- Update staging to 24ed50534756cfd5023048a7bb56cbb1ea32ce54

* Wed Nov 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^6.git.ff2631c-ec.39
- Drop scale-dpi-signed (upstream)

* Tue Nov 24 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^6.git.ff2631c-ec.38
- Update to commit ff2631c6ed3d1721cd050d951671c307ade32b90
- Update staging to e91fe639122b69d6dab50d923ee65edd37bd0516

* Mon Nov 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^5.git.97027f8-ec.38
- winewayland: hide detached client surfaces (Lightroom loupe freeze)

* Sat Nov 21 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^5.git.97027f8-ec.37
- Update to commit 97027f879ba9a36dbe594720d4710818536e5433
- Update wine-staging to 2d14e13
- Refresh vulkan-swapchain-pnext context
- Rebase DPI patches on UINT dpi revert

* Fri Nov 20 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^4.git.76f8e94-ec.37
- Update to commit 76f8e9479548cbc5bdb8b3bd499e4768e7c25078

* Thu Nov 19 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^3.git.e2aa6cd-ec.37
- Update to commit e2aa6cd75ae60acd90ff384feee171ce994f0f6d
- Rebase subpage-guard-decommit (reset_page_vprot)
- Drop bylaws XSAVE_ARM64_SVE_HEADER (now upstream)

* Thu Nov 19 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^2.git.d66f0c9-ec.37
- icu: list only locales known to NLS (.NET CultureInfo enumeration)

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^2.git.d66f0c9-ec.36
- Update to commit d66f0c918e090bc167a76cd297fe3300a8453e56

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^1.git.433ffc8-ec.36
- Skip upstreamed staging ntdll-guard_page

* Tue Nov 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^1.git.433ffc8-ec.35
- Update to commit 433ffc868d5daae7fb4c4640028abe4295e0ab57

* Mon Nov 16 2026 Lachlan Marie <lchlnm@pm.me> - 11.22^0.git.9f8c4ae-ec.35
- Update to 11.22
- Update staging to 40ab84054fe2ead6c689de31405ba36269e9ee3a

* Sun Nov 15 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^2.git.78e5220-ec.35
- winewayland: keep icon buffer alive until icon is replaced
- dbghelp: fix NULL deref in SymFromIndex on PDB locals
- ntdll: ACPI firmware tables

* Mon Nov 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^2.git.78e5220-ec.34
- winewayland: keep owned popups above child client surfaces

* Mon Nov 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^2.git.78e5220-ec.33
- winebth: only create PnP devices for paired devices

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^2.git.78e5220-ec.32
- Add UnregisterApplicationRecoveryCallback (Lightroom exit abort)

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^2.git.78e5220-ec.31
- Update to commit 78e52205d9b9ac1c7e6f55fc613b882f1ad093d9
- Update wine-staging to 5fbef16
- Rebase bylaws patch (ARM64 context defines, map randomization)
- Package capabilityaccessmanagerclient.dll

* Sat Oct 31 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^1.git.2528aff-ec.31
- Update wine-staging to 04414fe
- Re-enable dcomp-DCompositionCreateDevice2

* Fri Oct 30 2026 Lachlan Marie <lchlnm@pm.me> - 11.21^0.git.2528aff-ec.31
- Update to 11.21
- Rebase stale-client-surfaces patch
- Skip staging dcomp-DCompositionCreateDevice2 until rebased

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^6.git.66caeb4-ec.31
- Map shared PE sections larger than a host page

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^6.git.66caeb4-ec.30
- Update to commit 66caeb46aea4aa8fe6f87b7a209e7867651c09dd
- Package mfwmaaec.dll

* Wed Oct 28 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^5.git.0738d52-ec.30
- Update to commit 0738d528db522f52d9d75f2aec712688dd31d1d2

* Tue Oct 27 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^4.git.f343ca6-ec.30
- Update to commit f343ca6085bfac807c33e9c1a8a43105071f1416

* Mon Oct 26 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^3.git.e3c3d34-ec.30
- Update to commit e3c3d348676128bc745c40aa6397b51951ef1cd6

* Tue Oct 20 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^2.git.840a939-ec.30
- Update to commit 840a939ee526137639665ff5f587224d6a36403f

* Sat Oct 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.20^1.git.7298a81-ec.30
- Update to 11.20
- Staging 711f5be
- Drop merged EGL display extensions patch

* Tue Oct 13 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.29
- Skip autofs mounts in drive device lookup

* Sun Oct 11 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.28
- Fix msvcp120_app money id forwards

* Sun Oct 11 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.27
- Export msvcp money facet ids (FreeOrion)

* Sun Oct 11 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.26
- Stop scanf %f taking d as exponent (Warsow UI)

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.25
- Keep forced-fullscreen windows on output (Freeciv clicks)

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.24
- Expose EXT_dsa procs to GLEW (Pioneer)

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.23
- Backport EGL display extension merge (Red Eclipse white world)

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.22
- Fix UTF-8 locale names in msvcrt (Luanti)

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.21
- Fix double DPI zoom in mshtml (Lightroom About)

* Fri Oct 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^1.git.2031547-ec.20
- Update to 2031547, staging 2395d93
- Skip wininet-proxy_username staging set
- d3d8 is i386-only upstream
- Package wpnapps.dll

* Thu Oct 08 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.20
- Start with desktop as foreground window (Wwise audio)

* Wed Oct 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.19
- Keep layered windows layered on resize

* Wed Oct 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.18
- Report SDR white level

* Wed Oct 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.17
- Fix scrollbar orientation
- Close menus on Escape
- Fix mshtml document.open navigation
- Fix date picker field widths
- Fullscreen owned popups on their monitor
- Parent dialogs to nearest toplevel

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.16
- Request server-side decorations properly

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.15
- Fix negative MAT2 glyph scaling
- Run Lightroom CEF GPU in-process
- Stack ownerless popups over dialogs

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.14
- Support dead keys on Wayland
- Fix CEF helper crash (arm64ec varargs delay-load)

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.13
- Hide menu underlines until keyboard use
- Set xdg parent for owned windows

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.12
- Add xdg-session-management (window placement restore)
- Add ext-data-control clipboard
- Add xdg-system-bell, xdg-toplevel-tag
- Map touchpad pinch to Ctrl+wheel

* Mon Oct 05 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.11
- Fix winewayland scale-change deadlock
- Add touchpad smooth scrolling
- Keep thread stack size on 16K pages
- Bounds-check RtlIsEcCode
- Mark rethrow in msvcrt filter

* Sun Oct 04 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.10
- Fix windows snapping to wrong output
- Fix black Unity video on DX11

* Sun Oct 04 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.9
- Limit MEM_RESET to whole host pages
- Fix dsound 3D buffer input tail overflow
- Fix stale Wayland client surfaces on top

* Sun Oct 04 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.8
- Require wine-mono on Fedora 43
- Provide wine-core(wow64-libdir)

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.7
- Require FEX, dxvk, vkd3d-proton, d7vk, mono, gecko, ntsync

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.6
- Rebase on Fedora 11.0-4 spec
- Move to wine-wow64 libdir
- Rename wine-ntsync to ntsync-autoload
- Restore xattr support

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 11.19^0.git.455e350-ec.5
- Update to 11.19
- Drop staging d3d12 options structs (merged upstream)

* Fri Oct 02 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^5.git.13625e5-ec.4
- Update to commit 13625e51fd62639c8a60d7c2774ae70d93eaf446
- Update wine-staging to 6544c23

* Wed Sep 30 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^4.git.6880117-ec.3
- Make the largest output the primary display
- Never move borderless or fullscreen windows between outputs

* Tue Sep 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^4.git.6880117-ec.2
 - Update to commit 6880117619afdf62b4ccc40a8c6268c86613131f

* Tue Sep 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^3.git.4e819f0-ec.2
 - Stop fullscreen windows ping-ponging between outputs

* Sun Sep 27 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^3.git.4e819f0-ec.1
 - Update to wine 4e819f0, wine-staging cc193df

* Sat Sep 26 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^2.git.df15af3-ec.4
 - Raise guard faults only for the guard page itself on 16K hosts
 - Zero decommitted pages sharing a host page
 - Load images whose shared sections are not host page aligned

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^2.git.df15af3-ec.3
 - Fix missing 32-bit d3d8
 - Split 32-bit d3d10core, add 32-bit d3d12 alternatives

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^2.git.df15af3-ec.2
 - Make d3d12 an alternative

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^2.git.df15af3-ec.1
 - Update to commit df15af3652511150490934682202d45af892f887

* Tue Sep 22 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^1.git.4f4d68f-ec.1
 - Update to commit 4f4d68f6a784db76e66cf0f033f90b8288bba11e

* Mon Sep 21 2026 Lachlan Marie <lchlnm@pm.me> - 11.18^0.git.7b3fff7-ec.1
 - Update to commit 7b3fff76fa5178f6ce0141b2c776afa2a822f101
 - Add patches 603-620 from the 11.17/11.18 packages
 - Keep 32-bit only modules enabled on all archs
 - wine-mono 11.3.0
 - Package lsass.exe

* Tue Aug 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.16^1.git.111e519-ec.1
 - Update to commit 111e5197390aa008789b002222024229fa2b82cf

* Sun Aug 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.16^0.git.8da89f8-ec.1
 - Update to 11.16

* Fri Aug 21 2026 Lachlan Marie <lchlnm@pm.me> - 11.15^0.git.240b0e8-ec.1
 - Update to 11.15

* Sun Jul 26 2026 Lachlan Marie <lchlnm@pm.me> - 11.14^0.git.1012f3d-ec.1
 - Update to 11.14

* Fri Jul 24 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^7.git.b41409d-ec.1
 - Update to commit b41409d9be509207c16d814742ceb8273bc201fc

* Wed Jul 22 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^6.git.1f069f4-ec.1
 - Update to commit 1f069f492a487af1fe077f182ae753b58029d67c

* Tue Jul 21 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^5.git.7364e90-ec.1
 - Update to commit 7364e9021229f000670b42acfd8e2fb2d6c00cd7

* Sun Jul 19 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^4.git.e8781e7-ec.1
 - Update to commit e8781e7c8d0770186678c2dc7279bfc4506cfcb6

* Fri Jul 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^3.git.93e084a-ec.1
 - Update to commit 93e084a7df63faaf148b1c945b9a7c921d9584f4

* Fri Jul 17 2026 Fedora Release Engineering <releng@fedoraproject.org> - 11.0-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Wed Jul 15 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^2.git.d30dcd7-ec.1
 - Update to commit d30dcd75bc9f24277f13ae3605c8a4bb506885e4

* Tue Jul 14 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^1.git.0b0bef3-ec.1
 - Update to commit 0b0bef31ea443c54efe0a56c407711cfe194ccd4

* Sat Jul 11 2026 Lachlan Marie <lchlnm@pm.me> - 11.13^0.git.6eb2e4c-ec.1
 - Update to 11.13

* Fri Jul 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.12^2.git.f26c699-ec.1
 - Update to commit f26c699db5176caee6883210f949110de3af520d

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.12^1.git.49f3722-ec.1
 - Update to commit 49f37227f26ba0ca4c67173ca11b271e19ec19e7

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 11.12^0.git.996020f-ec.1
 - Update to 11.12

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^7.git.e3bb455-ec.1
 - Update to commit e3bb4552d761ce6a310321eb2d8fdb8fa6c46cbb

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^6.git.050651c-ec.1
 - Update to commit 050651c425a0a4d04ad137458e29d6f0837b61fc

* Sat Jun 20 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^5.git.ff95854-ec.1
 - Update to commit ff95854f8cc48de0301c5e03096ad9bd7c990227

* Fri Jun 19 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^4.git.0c7c13e-ec.1
 - Update to commit 0c7c13e12a1600d7929bb67735a44bb2062263a3

* Thu Jun 18 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^3.git.2927904-ec.1
 - Update to commit 2927904de2dc9c69bc1bd60a45c0839dad60eed9

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^2.git.0fd66c4-ec.1
 - Update to commit 0fd66c4ffe51ee5eb7219c3f42167b2d08c56e42

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^1.git.205d055-ec.1
 - Update to commit 205d055e14a1b00e7dd2fdc161bbd6f171ef8707

* Sat Jun 13 2026 Lachlan Marie <lchlnm@pm.me> - 11.11^0.git.f6c044e-ec.1
 - Update to 11.11

* Fri Jun 12 2026 Lachlan Marie <lchlnm@pm.me> - 11.10^4.git.aed575f-ec.1
 - Update to commit aed575f5bb5b6e9873199b00d53927dd0e598ce3

* Thu Jun 11 2026 Lachlan Marie <lchlnm@pm.me> - 11.10^3.git.71958c6-ec.1
 - Update to commit 71958c63809cbc925d994176adc9a11b087c172e

* Wed Jun 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.10^2.git.1328966-ec.1
 - Update to commit 13289668fd1e9ff331e56d36e111d74888f19e40

* Tue Jun 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.10^1.git.26bf0d2-ec.1
 - Update to commit 26bf0d20b79a2abe9b5aff382ca1e3d6679136ac

* Mon Jun 08 2026 Lachlan Marie <lchlnm@pm.me> - 11.10^0.git.b9f5aa4-ec.1
 - Update to 11.10

* Sat May 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.8^3.git.68dd9ef-ec.1
 - Update to commit 68dd9ef2cb5605069ab61a299e44f8d225d0f7c0

* Fri May 08 2026 Lachlan Marie <lchlnm@pm.me> - 11.8^2.git.04da356-ec.1
 - Update to commit 04da356a61047a8793a6586045479d4aa384e3de

* Thu May 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.8^1.git.2231b96-ec.1
 - Update to commit 2231b967d9e7f9712764c40aac235465d2890a1c

* Wed May 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.8^0.git.e985261-ec.1
 - Update to 11.8

* Sat May 02 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^8.git.03348fa-ec.1
 - Update to commit 03348fa7f617630a031bdaa187c3df244b79d5ab

* Thu Apr 30 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^7.git.1d744d4-ec.1
 - Update to commit 1d744d4ca948c7ea403a786f21c5fe4ef6de08fe

* Wed Apr 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^6.git.1535a94-ec.1
 - Update to commit 1535a9411986b3539f4d9b9fd9d69b73d7e9132c

* Tue Apr 28 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^5.git.ab6f458-ec.1
 - Update to commit ab6f4584b89f28504b0b277c0b4c723a86b4d6b7

* Sun Apr 26 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^4.git.4ec09e2-ec.1
 - Update to commit 4ec09e2940b55f0fbfa5763f073187bdc1b61896

* Sat Apr 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^3.git.607d214-ec.1
 - Update to commit 607d214b9b33be8ee7377f194a98c01a36af803c

* Fri Apr 24 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^2.git.9f4295c-ec.1
 - Update to commit 9f4295cec027d260c39fcf167b063acd939e5fc6

* Wed Apr 22 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^1.git.96d5f4d-ec.1
 - Update to commit 96d5f4d0eaf662cac8300511808cead0eedfdf66

* Mon Apr 20 2026 Lachlan Marie <lchlnm@pm.me> - 11.7^0.git.f051a28-ec.1
 - Update to 11.7

* Thu Apr 16 2026 Lachlan Marie <lchlnm@pm.me> - 11.6^1.git.ada7c06-ec.1
 - Update to commit ada7c06102789033fec9ed9bc07e9a863afd8480

* Sat Apr 04 2026 Lachlan Marie <lchlnm@pm.me> - 11.6^0.git.6e073d2-ec.1
 - Update to 11.6

* Thu Apr 02 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^8.git.4f79f8f-ec.1
 - Update to commit 4f79f8ff75beeb6ad4a9f5c7c6aa48d6dd700b2a

* Wed Apr 01 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^7.git.f6beb92-ec.1
 - Update to commit f6beb92595ecd0b978fc3d5ed8d28ac2faac77cd

* Tue Mar 31 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^6.git.614887f-ec.1
 - Update to commit 614887f33c5a0269d5e2feff6891e3e90d0f77ee

* Sun Mar 29 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^5.git.53d513e-ec.1
 - Update to commit 53d513e626205d5506b7e959bf73b22fd1c17908

* Fri Mar 27 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^4.git.9aa9719-ec.1
 - Update to commit 9aa97196729c736545f683b27247c1857d9aa9eb

* Wed Mar 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^3.git.fda4c08-ec.1
 - Update to commit fda4c08ffdc627ccf88a79c84d0599ef1371c8ef

* Tue Mar 24 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^2.git.91b0817-ec.1
 - Update to commit 91b081763ce78a7323d886ad3441f0b9e1fd7909

* Mon Mar 23 2026 Lachlan Marie <lchlnm@pm.me> - 11.5^1.git.1dbc940-ec.1
 - Update to commit 1dbc94083d1b508c3708c857b1715f9d379aa78a

* Mon Mar 16 2026 Lachlan Marie <lchlnm@pm.me> - 11.4^1.git.3d128be-ec.1
 - Update to commit 3d128be6400b3869119d293d0c8fa9e7702978f8

* Sat Mar 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.3^32.git.cc893ef-ec.1
 - Update to commit cc893ef9cb17b994bfd1f1a1f7355be55e615623

* Fri Mar 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.3^31.git.ec692c9-ec.1
 - Update to commit ec692c965f792f1cd453e0aa35fca8189d1f0b56

* Thu Mar 05 2026 Lachlan Marie <lchlnm@pm.me> - 11.3^30.git.6df3c8f-ec.1
 - Update to commit 6df3c8fb34be21c1de2d8375ea25c9fe7cbdc242

* Tue Mar 03 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^29.git.5e5bc09-ec.1
 - Update to commit 5e5bc095ed7fa8f5790eff86487a7b46e3fbc3ae

* Sun Mar 01 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^28.git.739ca45-ec.1
 - Update to commit 739ca45017f7385340d82c9f8c35716ca6466473

* Sun Jan 25 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^26.git.afba987-ec.1
 - Update to commit afba987dda1430dc0d9f36fc6f27cd3584bce79e

* Wed Jan 21 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^25.git.4de3377-ec.1
 - Update to commit 4de3377785fd8d14a90ee3b2c1d7886689d241ed

* Sat Jan 17 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^24.git.905be52-ec.1
 - Update to commit 905be521d322c85bb63b34ab9230b4bab791fb0b

* Sat Jan 17 2026 Fedora Release Engineering <releng@fedoraproject.org> - 11.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Wed Jan 14 2026 Lachlan Marie <lchlnm@pm.me> - 11.0^23.git.db11d0f-ec.1
 - Update to commit db11d0fe6a169c457e23d007e20404643d067aa8

* Wed Jan 14 2026 Michael Cronenworth <mike@cchtml.com> - 11.0-2
- wine-mono 10.4.1

* Tue Jan 13 2026 Michael Cronenworth <mike@cchtml.com> - 11.0-1
- version update

* Sat Jan 10 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^22.git.b3319fa-ec.1
 - Update to commit b3319fa671a1f9f7b7aa09e9d9016b250cb848cb

* Fri Jan 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^21.git.bad7380-ec.1
 - Update to commit bad7380f3dfe9ef18844fd97b5d99df65a96628a

* Fri Jan 09 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^20.git.901a680-ec.1
 - Update to commit 901a680cb080d29049e6a953b09b36a69523697f

* Wed Jan 07 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^19.git.4164535-ec.1
 - Update to commit 4164535eac54a2c5d561cd996c247e7a84644400

* Tue Jan 06 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^18.git.97033f3-ec.1
 - Update to commit 97033f3faa3eda73a34f77689610a20243c747b6

* Sat Jan 03 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc4^17.git.bf58f1c-ec.1
 - Update to commit bf58f1c4185c4067dd3d31179fdccb9e16c2aea1

* Thu Jan 01 2026 Lachlan Marie <lchlnm@pm.me> - 11.0rc3^16.git.a82d717-ec.1
 - Update to commit a82d717ce63965bec9a06eb1452b3d09b78a6021

* Sat Dec 27 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc3^15.git.ca1a99f-ec.1
 - Update to commit ca1a99f22adca7aaf4eab7bec10f7a3bc8c62314

* Fri Dec 26 2025 Michael Cronenworth <mike@cchtml.com> - 10.20-5
- Fix x86_64 alternatives upgrade path

* Wed Dec 24 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc3^14.git.3d9b48b-ec.1
 - Update to commit 3d9b48bc5e443f83653faf48653573da880d9008

* Tue Dec 23 2025 Michael Cronenworth <mike@cchtml.com> - 10.20-4
- Account for alternatives in upgrade path

* Sat Dec 20 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^13.git.72b941e-ec.1
 - Update to commit 72b941ef7393c0052b0288e0dbb7185201296a09

* Fri Dec 19 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^12.git.2dad2e7-ec.1
 - Update to commit 2dad2e74764b61ed0c569b477d425dd49262888c

* Thu Dec 18 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^11.git.11728e0-ec.1
 - Update to commit 11728e0a9c58f1b7a8d320b05f1ce40e4fa3c790

* Wed Dec 17 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^10.git.5c5e202-ec.1
 - Update to commit 5c5e2023de7c72d5ee879d37f752838501f16e08

* Tue Dec 16 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^9.git.6a378cb-ec.1
 - Update to commit 6a378cbd208bab39bd4fed01aae643e22233fee4

* Sat Dec 13 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^8.git.0f4bed5-ec.1
 - Update to commit 0f4bed55db21d5dd1e3c671ca3a2f33c9c383e4b

* Fri Dec 12 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^7.git.8545d9d-ec.1
 - Update to commit 8545d9d9121150788dd1bcb03fb0784f5c425641

* Thu Dec 11 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^5.git.9daccb7-ec.1
 - Update to commit 9daccb73269d4877cf02a6c44526a563ecc219c3

* Wed Dec 10 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^6.git.e5d435e-ec.1
 - Update to commit e5d435e3b8090c5ea8593bcd1039c78b90220b3e

* Tue Dec 09 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^5.git.d60f828-ec.1
 - Update to commit d60f8286056559233e992c4084f31990723849b6

* Tue Dec 09 2025 Michael Cronenworth <mike@cchtml.com> - 10.20-3
- Bring sanity to the upgrade path, credit Gordon Messmer (RHBZ#2401666)

* Sun Dec 07 2025 Lachlan Marie <lchlnm@pm.me> - 11.0rc1^4.git.a3d49db-ec.1
 - Update to commit a3d49dbc8db25fdd5907b497f7993d214bf8d0b8

* Thu Dec 04 2025 Lachlan Marie <lchlnm@pm.me> - 10.20^3.git.c823c3d-ec.1
 - Update to commit c823c3d99679be11f6814888a0f86c247f87cdf1

* Wed Dec 03 2025 Lachlan Marie <lchlnm@pm.me> - 10.20^2.git.a8fb8d4-ec.1
 - Update to commit a8fb8d484e469691e372cc1198f4631eb059723a

* Tue Dec 02 2025 Lachlan Marie <lchlnm@pm.me> - 10.20^1.git.d671927-ec.1
 - Update to commit d671927488486b8541cc235a73c94989a21e9caa

* Mon Dec 01 2025 Michael Cronenworth <mike@cchtml.com> - 10.20-2
- remove Conflicts

* Mon Dec 01 2025 Michael Cronenworth <mike@cchtml.com> - 10.20-1
- version update

* Sat Nov 29 2025 Lachlan Marie <lchlnm@pm.me> - 10.20^0.git.4dfbf07-ec.1
 - Update to commit 4dfbf077cf708e4bbffa8e086d78d6652bbd69d8

* Sat Nov 22 2025 Lachlan Marie <lchlnm@pm.me> - 10.19^0.git.548ee6c-ec.1
 - Update to commit 548ee6cc0f6fec0acd88218700b2d50cddbf0630

* Fri Nov 21 2025 Michael Cronenworth <mike@cchtml.com> - 10.19-2
- wine-ntsync rename to ntsync-autoload

* Tue Nov 18 2025 Michael Cronenworth <mike@cchtml.com> - 10.19-1
- version update
