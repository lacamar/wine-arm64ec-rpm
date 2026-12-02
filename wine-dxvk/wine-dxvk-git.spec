# _libdir was restructured in F42 wine package to support a directory/symlink replacement
%global _libdir %{_libdir}/wine-wow64

%global bumpver 28
%global tag 3.1.1

%global commit 736e80bedeb48a74c882fef0f96745eacd694b4e
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global debug_package %{nil}

%global winepedir aarch64-windows
%global __brp_llvm_compile_lto_elf %nil
%global __brp_strip_lto %nil
%global __brp_strip_static_archive %nil

Name:           wine-dxvk-git
Version:        %{tag}^%{bumpver}.git.%{shortcommit}
Release:        ec7%{?dist}
Summary:        Vulkan-based implementation of D3D8, 9, 10 and 11 for Linux / Wine (ARM64EC)

Conflicts:      wine-dxvk
Provides:       wine-dxvk = %{version}-%{release}

License:        zlib AND MIT
URL:            https://github.com/doitsujin/dxvk
Source0:        https://github.com/doitsujin/dxvk/archive/%{commit}/dxvk-%{shortcommit}.tar.gz
Source1:        https://github.com/bylaws/llvm-mingw/releases/download/20250920/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64.tar.xz


%{lua:
local externals = {
  { name="dxbc-spirv", ref="ffb2ce3", owner="doitsujin", path="subprojects/dxbc-spirv", license="MIT" },
  { name="SPIRV-Headers", ref="c8ad050", owner="KhronosGroup", path="subprojects/dxbc-spirv/submodules/spirv_headers", version="1.4.328.1", license="CC0" },
  { name="libdisplay-info", ref="e318319", owner="doitsujin", path="subprojects/libdisplay-info",  license="MIT" },
  { name="SPIRV-Headers", ref="04f10f6", owner="KhronosGroup", path="include/spirv", version="1.3.341.0", license="CC0" },
  { name="Vulkan-Headers", ref="6802bb4", owner="KhronosGroup", path="include/vulkan", version="1.4.363.0", license="Apache-2.0" },
  { name="mingw-directx-headers", ref="9df86f2", owner="misyltoad", path="include/native/directx", license="LGPL v2.1" },
}

for i, s in ipairs(externals) do
  si = 100 + i
  print(string.format("Source%d: https://github.com/%s/%s/archive/%s/%s-%s.tar.gz", si, s.owner, s.name, s.ref, s.name, s.ref).."\n")
  if s.bcond and not rpm.isdefined(string.format("with_%s", s.bcond)) then goto continue1 end
  print(string.format("Provides: bundled(%s) = %s", (s.package or s.name), (s.version or "0")).."\n")
  ::continue1::
end

function print_setup_externals()
  for i, s in ipairs(externals) do
    si = 100 + i
    if s.bcond and not rpm.isdefined(string.format("with_%s", s.bcond)) then goto continue2 end
    print(string.format("mkdir -p %s", (s.path or s.name)).."\n")
    print(string.format("tar -xzf %s --strip-components=1 -C %s", rpm.expand("%{SOURCE"..si.."}"), (s.path or s.name)).."\n")
    ::continue2::
  end
end
}



BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  glslang
BuildRequires:  meson
BuildRequires:  wine-devel

BuildRequires:  mingw64-filesystem
BuildRequires:  mingw64-binutils
BuildRequires:  mingw64-headers
BuildRequires:  mingw64-cpp
BuildRequires:  mingw64-gcc
BuildRequires:  mingw64-gcc-c++
BuildRequires:  mingw64-winpthreads-static
BuildRequires:  mingw64-vulkan-headers
BuildRequires:  mingw64-spirv-headers

Requires(posttrans): vulkan-tools

Requires:       wine-core(wow64-libdir)
Requires:       wine-dxvk-dxgi = %{version}-%{release}
Requires:       vulkan-loader

# We want x86_64 users to always have also 32 bit lib, it's the same what wine does

# Recommend also d3d8, d3d9, and d3d10
Recommends:     wine-dxvk-d3d8  = %{version}-%{release}
Recommends:     wine-dxvk-d3d9  = %{version}-%{release}
Recommends:     wine-dxvk-d3d10 = %{version}-%{release}

Requires(posttrans):   %{_sbindir}/alternatives wine-core
Requires(preun):       %{_sbindir}/alternatives

ExclusiveArch:  aarch64

Provides:       bundled(libdisplay-info) = 0.5.0~dev^gite318319

%description
%{summary}

%package dxgi
Summary:        DXVK DXGI implementation

Conflicts:     wine-dxvk-dxgi
Provides:      wine-dxvk-dxgi = %{version}-%{release}

%description dxgi
%{summary}

This package does not enable the use of this DXGI implementation,
it should be installed and overridden per prefix.

%package d3d10
Summary:        DXVK D3D10 implementation

Requires:       wine-dxvk = %{version}-%{release}

Conflicts:     wine-dxvk-d3d10
Provides:      wine-dxvk-d3d10 = %{version}-%{release}

%description d3d10
%{summary}

%package d3d9
Summary:        DXVK D3D9 implementation

Requires:       wine-dxvk = %{version}-%{release}

Conflicts:     wine-dxvk-d3d9
Provides:      wine-dxvk-d3d9 = %{version}-%{release}

%description d3d9
%{summary}

%package d3d8
Summary:        DXVK D3D8 implementation

Requires:       wine-dxvk = %{version}-%{release}

Conflicts:     wine-dxvk-d3d8
Provides:      wine-dxvk-d3d8 = %{version}-%{release}

%description d3d8
%{summary}

%prep
%autosetup -n dxvk-%{commit} -a1 -p1
%{lua: print_setup_externals()}

cat << EOF > build-arm64ec.txt
[binaries]
ar = 'arm64ec-w64-mingw32-ar'
c = 'arm64ec-w64-mingw32-gcc'
cpp = 'arm64ec-w64-mingw32-g++'
ld = 'arm64ec-w64-mingw32-ld'
windres = 'arm64ec-w64-mingw32-windres'
strip = 'strip'
widl = 'arm64ec-w64-mingw32-widl'
pkgconfig = 'aarch64-linux-gnu-pkg-config'

[host_machine]
system = 'windows'
cpu_family = 'aarch64'
cpu = 'aarch64'
endian = 'little'
EOF

cat << EOF > build-i686.txt
[binaries]
ar = 'i686-w64-mingw32-ar'
c = 'i686-w64-mingw32-gcc'
cpp = 'i686-w64-mingw32-g++'
ld = 'i686-w64-mingw32-ld'
windres = 'i686-w64-mingw32-windres'
strip = 'strip'
widl = 'i686-w64-mingw32-widl'

[host_machine]
system = 'windows'
cpu_family = 'x86'
cpu = 'i686'
endian = 'little'
EOF


%build
%undefine __brp_strip_lto
%undefine __brp_strip_static_archive
%undefine _auto_set_build_flags

export CFLAGS="-DNDEBUG -fPIC -O2 -pthread -fno-strict-aliasing -fno-stack-protector -fno-lto"
export CXXFLAGS="${CFLAGS} -fpermissive"
export LDFLAGS="-fPIC -Wl,--sort-common -Wl,--gc-sections -Wl,-O1 -fno-lto"
export PATH="$PWD/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64/bin:$PATH"
%meson --cross-file build-arm64ec.txt --buildtype=release -Dbuild_id=true
%meson_build
meson setup --cross-file build-i686.txt --buildtype=release -Dbuild_id=true build-i686
meson compile -C build-i686 %{?_smp_mflags}


%install
%meson_install
winebuild --builtin %{buildroot}%{_bindir}/dxgi.dll
winebuild --builtin %{buildroot}%{_bindir}/d3d8.dll
winebuild --builtin %{buildroot}%{_bindir}/d3d9.dll
winebuild --builtin %{buildroot}%{_bindir}/d3d10core.dll
winebuild --builtin %{buildroot}%{_bindir}/d3d11.dll

rm -rf %{buildroot}%{_libdir}

mkdir -p %{buildroot}%{_libdir}/wine/%{winepedir}/
install -p -m 644 %{buildroot}%{_bindir}/dxgi.dll %{buildroot}%{_libdir}/wine/%{winepedir}/dxvk-dxgi.dll
install -p -m 644 %{buildroot}%{_bindir}/d3d8.dll %{buildroot}%{_libdir}/wine/%{winepedir}/dxvk-d3d8.dll
install -p -m 644 %{buildroot}%{_bindir}/d3d9.dll %{buildroot}%{_libdir}/wine/%{winepedir}/dxvk-d3d9.dll
install -p -m 644 %{buildroot}%{_bindir}/d3d10core.dll %{buildroot}%{_libdir}/wine/%{winepedir}/dxvk-d3d10core.dll
install -p -m 644 %{buildroot}%{_bindir}/d3d11.dll %{buildroot}%{_libdir}/wine/%{winepedir}/dxvk-d3d11.dll

mkdir -p %{buildroot}%{_libdir}/wine/i386-windows/
for dll in dxgi d3d8 d3d9 d3d10core d3d11; do
    install -p -m 644 $(find build-i686/src -name $dll.dll) %{buildroot}%{_libdir}/wine/i386-windows/dxvk-$dll.dll
    winebuild --builtin %{buildroot}%{_libdir}/wine/i386-windows/dxvk-$dll.dll
done

# Clean-up
rm -rf %{buildroot}%{_bindir} %{buildroot}%{_includedir}

%posttrans
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d11.dll 'wine-d3d11%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d11.dll 5
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d11.dll 'wine-d3d11(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d11.dll 5
else
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d11.dll 'wine-d3d11%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d11.dll 20
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d11.dll 'wine-d3d11(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d11.dll 20
fi

%posttrans dxgi
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/dxgi.dll 'wine-dxgi%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-dxgi.dll 5
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/dxgi.dll 'wine-dxgi(x86-32)' %{_libdir}/wine/i386-windows/dxvk-dxgi.dll 5
else
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/dxgi.dll 'wine-dxgi%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-dxgi.dll 20
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/dxgi.dll 'wine-dxgi(x86-32)' %{_libdir}/wine/i386-windows/dxvk-dxgi.dll 20
fi

%posttrans d3d10
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d10core.dll 'wine-d3d10core%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d10core.dll 5
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d10core.dll 'wine-d3d10core(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d10core.dll 5
else
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d10core.dll 'wine-d3d10core%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d10core.dll 20
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d10core.dll 'wine-d3d10core(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d10core.dll 20
fi

%posttrans d3d9
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d9.dll 'wine-d3d9%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d9.dll 5
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d9.dll 'wine-d3d9(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d9.dll 5
else
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d9.dll 'wine-d3d9%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d9.dll 20
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d9.dll 'wine-d3d9(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d9.dll 20
fi

%posttrans d3d8
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d8.dll 'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d8.dll 5
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d8.dll 'wine-d3d8(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d8.dll 5
else
    %{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d8.dll 'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d8.dll 20
    %{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d8.dll 'wine-d3d8(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d8.dll 20
fi

%postun
%{_sbindir}/alternatives --remove 'wine-d3d11%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d11.dll
%{_sbindir}/alternatives --remove 'wine-d3d11(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d11.dll

%postun d3d10
%{_sbindir}/alternatives --remove 'wine-d3d10core%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d10core.dll
%{_sbindir}/alternatives --remove 'wine-d3d10core(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d10core.dll

%postun d3d9
%{_sbindir}/alternatives --remove 'wine-d3d9%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d9.dll
%{_sbindir}/alternatives --remove 'wine-d3d9(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d9.dll

%postun d3d8
%{_sbindir}/alternatives --remove 'wine-d3d8%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-d3d8.dll
%{_sbindir}/alternatives --remove 'wine-d3d8(x86-32)' %{_libdir}/wine/i386-windows/dxvk-d3d8.dll

%postun dxgi
%{_sbindir}/alternatives --remove 'wine-dxgi%{?_isa}' %{_libdir}/wine/%{winepedir}/dxvk-dxgi.dll
%{_sbindir}/alternatives --remove 'wine-dxgi(x86-32)' %{_libdir}/wine/i386-windows/dxvk-dxgi.dll

%files
%license LICENSE
%doc README.md
%{_libdir}/wine/%{winepedir}/dxvk-d3d11.dll
%{_libdir}/wine/i386-windows/dxvk-d3d11.dll

%files d3d10
%license LICENSE
%{_libdir}/wine/%{winepedir}/dxvk-d3d10core.dll
%{_libdir}/wine/i386-windows/dxvk-d3d10core.dll

%files d3d9
%license LICENSE
%{_libdir}/wine/%{winepedir}/dxvk-d3d9.dll
%{_libdir}/wine/i386-windows/dxvk-d3d9.dll

%files d3d8
%license LICENSE
%{_libdir}/wine/%{winepedir}/dxvk-d3d8.dll
%{_libdir}/wine/i386-windows/dxvk-d3d8.dll

%files dxgi
%license LICENSE
%{_libdir}/wine/%{winepedir}/dxvk-dxgi.dll
%{_libdir}/wine/i386-windows/dxvk-dxgi.dll

%changelog
* Thu Dec 03 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^28.git.736e80b-ec7
- Update to commit 736e80bedeb48a74c882fef0f96745eacd694b4e

* Tue Dec 01 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^27.git.a541938-ec7
- Update to commit a541938e36e05871764eba77c324accfb864d2e1

* Mon Nov 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^26.git.3ae9055-ec7
- Update to commit 3ae9055e2158d3d21e3cbc3756b5b7786e6309e8

* Sun Nov 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^25.git.6ff50c0-ec7
- Update to commit 6ff50c08aa00a2ce877e8460333690b41d87203e

* Sat Nov 28 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^24.git.85ff301-ec7
- Update to commit 85ff3014ee30d10050d23d051c27122701b31acc

* Fri Nov 27 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^23.git.1011dd9-ec7
- Update to commit 1011dd97474a1c8c2608f3466429e4df45b36b7c

* Thu Nov 26 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^22.git.6e25a5e-ec7
- Update to commit 6e25a5e7af5a05e5729e7abc5bf1184df9242e2a

* Wed Nov 25 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^21.git.654a241-ec7
- Update to commit 654a2410e795883bca660383c95a09a0c00e471e

* Tue Nov 24 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^20.git.f6924e4-ec7
- Update to commit f6924e4081dd0512ea12e9789633dd3b32b6da30

* Sun Nov 22 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^19.git.9e57fa0-ec7
- Update to commit 9e57fa0b2c5b495ba1c890017d659935e5f1df65

* Sat Nov 21 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^18.git.f90f1bf-ec7
- Update to commit f90f1bf180f41356695ddf3df6af62119fb64a3e

* Thu Nov 19 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^17.git.d9af364-ec7
- Update to commit d9af36496fef7a5b24f0b916bfd578b9f875d9b1

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^16.git.ad73cfe-ec7
- Update to commit ad73cfe0480be1b95fd2992e5f418ca2d0483cdb

* Tue Nov 17 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^15.git.c6f453f-ec7
- Update to commit c6f453f710a6be3246e893068b44ec5136929d8e

* Sun Nov 15 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^14.git.71bf4ba-ec7
- Update to commit 71bf4bad427dd6a6a338d6768812110c61bb4503

* Sat Nov 14 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^13.git.3e65fd3-ec7
- Update to commit 3e65fd34fd7890a510ee2639a41a4eb14c4b4113

* Sat Nov 14 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^12.git.2e8e3b0-ec7
- Update to commit 2e8e3b04ce5e22f64b6e2fbadad0efdefdcf19e7

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^11.git.829e377-ec7
- Update to commit 829e377d2d5cf4b07455412fcabed66a1bf4390c
- Update dxbc-spirv

* Fri Oct 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^10.git.78cdf8f-ec7
- Update to commit 78cdf8f1e62954eda30c382dfb13e65d6d43ba4b

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^9.git.2b804af-ec7
- Update to commit 2b804afc30e632c8479d4d805aea85b04c730cd9

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^8.git.0cfe089-ec7
- Update to commit 0cfe0898289fb11e3d8d0e1c62cd344b825b7d57
- Update dxbc-spirv, Vulkan-Headers

* Fri Oct 09 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^7.git.d30be2b-ec7
- Version wine-dxvk Provides
- vulkan-tools for posttrans

* Sun Oct 04 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^7.git.d30be2b-ec6
- Require wine-core(wow64-libdir)

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^7.git.d30be2b-ec5
 - Move to wine-wow64 libdir

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^7.git.d30be2b-ec4
 - Update to commit d30be2baea02a67b9502bffda0ec8b0d915bb3d2
 - Update dxbc-spirv to c7f0697

* Sat Sep 26 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^6.git.52fe923-ec3
 - Update to commit 52fe923ca1496c8e44789b613fab8611dfcb5c4a

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^5.git.25ca63f-ec3
 - Add 32-bit DLLs

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^5.git.25ca63f-ec2
 - Update to commit 25ca63f17f34bdc05a39873ee63907d3cbbfa030

* Tue Sep 22 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^4.git.ba62c42-ec2
 - Update to commit ba62c4270969b9db525311d53ee2b9a60ea4b860

* Mon Sep 21 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^3.git.40e0164-ec2
 - Drop gcc-only flags breaking meson arg probes
 - Fix missing Win32 WSI

* Sun Sep 20 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^3.git.40e0164-ec1
 - Update to commit 40e01640396d03f9fddeb697f5ee00ae893ecb75

* Sat Sep 19 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^2.git.076922b-ec1
 - Update to commit 076922bd242f29d359448cf56a79df853ee39032

* Sat Sep 19 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^1.git.260237c-ec1
 - Update to commit 260237cdce4dd9cd6c7d266de57aa31cf5997ef4

* Tue Sep 15 2026 Lachlan Marie <lchlnm@pm.me> - 3.1.1^0.git.7df3596-ec1
 - Update to 3.1.1

* Tue Sep 15 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^5.git.878473b-ec1
 - Update to commit 878473bafd6e0595ffd71eff0e6b2d9e45f00a20

* Wed Sep 09 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^4.git.8759acd-ec1
 - Update to commit 8759acd15dc79c8a92f5dd028b9e0d81a153c262

* Wed Sep 09 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^3.git.c833ea7-ec1
 - Update to commit c833ea7e9af2a22ea6c88a202f95517f100ed945

* Fri Sep 04 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^2.git.d7ac258-ec1
 - Update to commit d7ac2580aa274a14a500e74edbe4ec6aae250e4a

* Mon Aug 31 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^1.git.adeda66-ec1
 - Update to commit adeda6639a09ad1b6a1b7c4158a781ffaf68947d

* Mon Aug 31 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^0.git.70d7508-ec1
 - Update to 3.1

* Thu Aug 27 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^15.git.d647fdf-ec1
 - Update to commit d647fdf3c554ba917f88e01374602e06f664491d

* Tue Aug 25 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^14.git.9cd6755-ec1
 - Update to commit 9cd6755b1d8416ac7d4b13542a72465d64c6b967

* Tue Aug 25 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^13.git.88bfe4e-ec1
 - Update to commit 88bfe4e7e18a18d97fbae2593e9db624484837a2

* Sun Aug 23 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^12.git.708fd7d-ec1
 - Update to commit 708fd7dc071d46ad24b1a028626a0279ec928c1e

* Fri Aug 21 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^11.git.a3e186a-ec1
 - Update to commit a3e186ae547829bb397f5c20e4675c642a993a44

* Mon Aug 10 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^10.git.3a4c6fa-ec1
 - Update to commit 3a4c6fa3cb1548d56a90a38dd8f526b6c13e63fd

* Sat Aug 08 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^9.git.c935e69-ec1
 - Update to commit c935e6914223b59ca8609a6e1e19e618130cc337

* Wed Aug 05 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^8.git.1aecb5d-ec1
 - Update to commit 1aecb5d9f5ea1fad4aabcd598b8a84db45ac243b

* Sun Aug 02 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^7.git.19dd2bb-ec1
 - Update to commit 19dd2bb4510757739bf35e73d7154fae4be85e1b

* Thu Jul 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^6.git.6227b63-ec1
 - Update to commit 6227b633e8d528952873c4c146773663964fcb31

* Thu Jul 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^5.git.83f167d-ec1
 - Update to commit 83f167d2739a7e34d364a00e176731d2d75a2c59

* Thu Jul 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^4.git.6c7162f-ec1
 - Update to commit 6c7162fb10e1efb6e31e8cc3eb09a4afd6954e88

* Tue Jul 28 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^3.git.c96835b-ec1
 - Update to commit c96835baa0cca4f425113a3f5715edc8d58e3984

* Fri Jul 24 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^2.git.1a5919b-ec1
 - Update to commit 1a5919b7edd111887648d1e8bf0c32733e2e00d3

* Mon Jul 20 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^1.git.0ff9cd3-ec1
 - Update to commit 0ff9cd328ca23b4da0f525bdded98a01d7e547a7

* Sun Jul 19 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.2^0.git.6b20f62-ec1
 - Update to 3.0.2

* Fri Jul 17 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^7.git.dbfb867-ec1
 - Update to commit dbfb8677186c5b9e7bab408d1b94905274e2f47e

* Thu Jul 16 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^6.git.a137f78-ec1
 - Update to commit a137f78453239ae1e71c421770d7a4fe4f6c28aa

* Thu Jul 16 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^5.git.724e309-ec1
 - Update to commit 724e309304e4e0546e9b3f062643658d29895963

* Sun Jul 12 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^4.git.5098f1d-ec1
 - Update to commit 5098f1d0bd3e737ef0509ec51180cd01cfddd403

* Sat Jul 11 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^3.git.c8c49cc-ec1
 - Update to commit c8c49cc156f5044f9046ae5a8396a3a3aec2ed00

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^2.git.46a183b-ec1
 - Update to commit 46a183b55b29e5e62e88ddb1c798efcb1555893e

* Tue Jul 07 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^1.git.deed337-ec1
 - Update to commit deed3379a0061257504fbdcc2a386cd06fe06ffd

* Mon Jul 06 2026 Lachlan Marie <lchlnm@pm.me> - 3.0.1^0.git.c850747-ec1
 - Update to 3.0.1

* Thu Jul 02 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^8.git.eea51ba-ec1
 - Update to commit eea51bab77ec0449ab16f354af0747d7931400be

* Wed Jul 01 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^7.git.cdbccfe-ec1
 - Update to commit cdbccfe9709cb60b20d682aa39b1d67f2926fe3d

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^6.git.a9ab43b-ec1
 - Update to commit a9ab43b31d6ee5054a69d31080d43f867bed1d15

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^5.git.6454283-ec1
 - Update to commit 64542839fedb9684a5636660d1d138121ee17eec

* Mon Jun 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^4.git.3c6a6ff-ec1
 - Update to commit 3c6a6ff140392ca9d9e5d7b0ac5621c5842cdbbf

* Mon Jun 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^3.git.e0be8e8-ec1
 - Update to commit e0be8e84be6704c0b33425f5234a7dc462309b81

* Sun Jun 28 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^2.git.a4f7d10-ec1
 - Update to commit a4f7d1064d68f41d878c98a7ff22389c672b0704

* Sat Jun 27 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^1.git.0b49a39-ec1
 - Update to commit 0b49a39896f25896b83ed01c0609393dfc3bb85c

* Fri Jun 26 2026 Lachlan Marie <lchlnm@pm.me> - 3.0^0.git.97fe0c6-ec1
 - Update to 3.0

* Fri Jun 26 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^79.git.bba3848-ec1
 - Update to commit bba3848221dee97869d0aea8e783b914c3d86fec

* Wed Jun 24 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^78.git.8c3eaf9-ec1
 - Update to commit 8c3eaf980d7ff934f1e4834568220a0b09cdbad8

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^77.git.67dba69-ec1
 - Update to commit 67dba691fc01a0ae1b8821daafe97fbc53c5ceda

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^76.git.a465381-ec1
 - Update to commit a465381534cea1cdf12f08fc1ca9d10e7c083397

* Mon Jun 22 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^75.git.d435948-ec1
 - Update to commit d43594895e1c3036abbe323d1d33f373bcdddb85

* Sun Jun 21 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^74.git.8c9b482-ec1
 - Update to commit 8c9b4822dd40d35c9c786cc1bb2e20cf49734ec5

* Fri Jun 19 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^73.git.f1fa1a5-ec1
 - Update to commit f1fa1a53ffcab8f2ae215642594ca541cc5efab2

* Thu Jun 18 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^72.git.e1c3403-ec1
 - Update to commit e1c3403f5468b55fc396c60d249c3f63772020c6

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^71.git.7d9ec7d-ec1
 - Update to commit 7d9ec7d0a5d44612944702de63308a410205e50e

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^70.git.30f6f83-ec1
 - Update to commit 30f6f8338e3f88aadfd38aa8fc6fc0d35b1c70cc

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^69.git.660d382-ec1
 - Update to commit 660d382288ac9d09c55d71e905cf50feee2c5772

* Mon Jun 15 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^68.git.50c26a4-ec1
 - Update to commit 50c26a49c7b9d8c458c5562e87aa5aaac847b232

* Mon Jun 15 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^67.git.ea98788-ec1
 - Update to commit ea987889efefa0839fdbb889c6a14b29ba470da8

* Sat Jun 13 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^66.git.c655a16-ec1
 - Update to commit c655a1615d6c51260c28d990178d232e8b863b72

* Fri Jun 12 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^65.git.9aa4e3d-ec1
 - Update to commit 9aa4e3da8d026b767de3c530e3b6bd0cdd9b0a76

* Fri Jun 12 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^64.git.611e257-ec1
 - Update to commit 611e257a923856253ef5ff4706ae39fdf462bb83

* Thu Jun 11 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^63.git.b7f82b8-ec1
 - Update to commit b7f82b859993a3f69eea8e0af030184da947b317

* Wed Jun 10 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^62.git.eae7563-ec1
 - Update to commit eae756358b52bed8399904010f676883e5b4af27

* Wed Jun 10 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^61.git.9fbbc68-ec1
 - Update to commit 9fbbc689e1741bf378ebc1be7b512a13b0ff8c24

* Tue Jun 09 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^60.git.2cae043-ec1
 - Update to commit 2cae043bdf767c8a7a2e0ee8d41537acfe773e8e

* Mon Jun 08 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^59.git.80c80bf-ec1
 - Update to commit 80c80bf16022db039ef99582e7026e4cad73e2fd

* Sun Jun 07 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^58.git.385e95b-ec1
 - Update to commit 385e95bf9f36d53742339ef7a5901ae67d46507b

* Sat Jun 06 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^57.git.bf583bc-ec1
 - Update to commit bf583bc4ab89c8dc3f9ed2ae12314d04e7d7e574

* Fri Jun 05 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^56.git.b4acecb-ec1
 - Update to commit b4acecb052d119b2ce7f66e936a78eee6d21bc77

* Fri Jun 05 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^55.git.03e9438-ec1
 - Update to commit 03e9438d3d186375d9b241279549ea18fd2598ae

* Wed Jun 03 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^54.git.ab25913-ec1
 - Update to commit ab25913834c63633cf4bf53661e7407465383653

* Sun May 10 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^53.git.6e9b504-ec1
 - Update to commit 6e9b5047218f6a9e720730140cb97c9abd8ed697

* Fri May 08 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^52.git.2097f56-ec1
 - Update to commit 2097f566e49882a13d362a06fa5b61366a7dbc52

* Thu May 07 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^51.git.7caa5a9-ec1
 - Update to commit 7caa5a99dcd48f1cb3b2fef2396667393bc0eb5d

* Wed May 06 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^50.git.a9bdb29-ec1
 - Update to commit a9bdb2983641f3b1995fce6824d0922e968a01ed

* Mon May 04 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^49.git.c2308b6-ec1
 - Update to commit c2308b6bf136231fee5b02c525653a754ca296b8

* Sat May 02 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^48.git.d1b0151-ec1
 - Update to commit d1b0151cb40288de31d5af4a2e84173c3889afa2

* Fri May 01 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^47.git.ec9111c-ec1
 - Update to commit ec9111c07d58b74b63e00169f690a835547358c0

* Tue Apr 28 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^46.git.bcbc563-ec1
 - Update to commit bcbc563af48ea11eec7e3631c4648c71c2253f9d

* Sat Apr 25 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^45.git.e3d3f69-ec1
 - Update to commit e3d3f69fe3707a6c0b6886262d404f5af92b4b33

* Wed Apr 22 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^44.git.dd4b432-ec1
 - Update to commit dd4b432111528927738cabcc5642ab36c42adfde

* Wed Apr 22 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^43.git.d4486d5-ec1
 - Update to commit d4486d59b04bc7e92b563159831e51042f96d794

* Tue Apr 21 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^42.git.c276b56-ec1
 - Update to commit c276b56bb84b78b7e46493e82fd5837c16c690f5

* Mon Apr 20 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^41.git.1dd4ea3-ec1
 - Update to commit 1dd4ea327d85418922f7d3f920a8cebc41d2ce81

* Sat Apr 18 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^40.git.011706c-ec1
 - Update to commit 011706c611dbc34c31e0acd2eca249bc20542e48

* Sat Apr 18 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^39.git.1ffaccf-ec1
 - Update to commit 1ffaccfa1571323007c73086b2048d384e33469b

* Wed Apr 15 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^38.git.a1abc9c-ec1
 - Update to commit a1abc9c4a913aedc2a575a2ee8cc98011b4e5fa3

* Tue Apr 14 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^37.git.ba5ae90-ec1
 - Update to commit ba5ae90e0d6fa1e69794c00eabb767142cc4f8af

* Wed Apr 08 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^36.git.5af3710-ec1
 - Update to commit 5af3710cd1c4aba395640bddd74700e717e71f5c

* Mon Mar 23 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^35.git.1676dca-ec1
 - Update to commit 1676dcaf342a9b13af86c0464ad46235687727a6

* Mon Mar 23 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^35.git.1676dca-ec1
 - Update to commit 1676dcaf342a9b13af86c0464ad46235687727a6

* Sun Mar 15 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^34.git.3730b70-ec1
 - Update to commit 3730b707223a273fb1774f2f2ac3572d68c4dbe9

* Sun Mar 08 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^33.git.6f3a758-ec1
 - Update to commit 6f3a758f7982fc51a5ddd41f316aef13c6dd1285

* Fri Mar 06 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^32.git.59eb308-ec1
 - Update to commit 59eb3086c0f61884a5c7fc2c6c53ec5c3cc94e2c

* Thu Mar 05 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^31.git.9963ecd-ec1
 - Update to commit 9963ecdf00887cbbc45a634c02fe271b749d660e

* Mon Mar 02 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^30.git.e86d70d-ec1
 - Update to commit e86d70d36681dcf8185c938534b555341b6fbdcd

* Sat Feb 28 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^28.git.a00a8f7-ec1
 - Update to commit a00a8f70d4f7ad7a677cf298c6a6919fcdaed08f

* Sun Jan 25 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^27.git.c27ef1c-ec1
 - Update to commit c27ef1c43a93741ec1e8d1dc55b6bcf2444a471f

* Wed Jan 21 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^26.git.77d57f2-ec1
 - Update to commit 77d57f2dcf3d4df0c3904b3c47bd4d82a966d3a1

* Sun Jan 18 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^25.git.d6c19f9-ec1
 - Update to commit d6c19f9a1a2d4a07fe28c6ddaff9f4d9bfd80c1e

* Wed Jan 14 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^24.git.c10c75e-ec1
 - Update to commit c10c75ef36aa8029631d3172b21850325903958c

* Tue Jan 13 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^23.git.bb91ac5-ec1
 - Update to commit bb91ac525c24cb3c9aefc44348b553a75a4d6e21

* Sat Jan 10 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^22.git.b776f63-ec1
 - Update to commit b776f636cd3cf8c64b8f8267e2fd517955acaa09

* Mon Jan 05 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^21.git.f76b0ef-ec1
 - Update to commit f76b0ef88d1a5cf47cb0e89037f96572d20e2a51

* Mon Jan 05 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^20.git.a26a504-ec1
 - Update to commit a26a504cf5052fb1f1e52f420b9c14bc910554e6

* Thu Jan 01 2026 Lachlan Marie <lchlnm@pm.me> - 2.7.1^19.git.c774d93-ec1
 - Update to commit c774d93309ae5108f63c0051505c2eef79b00779

* Fri Dec 19 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^18.git.b650fae-ec1
 - Update to commit b650faef2604bbb55c769ed5cb0dbff9a5e449fb

* Thu Dec 18 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^17.git.5304f84-ec1
 - Update to commit 5304f84ed103bfdff2321254e5f6526a643c48ab

* Wed Dec 17 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^16.git.900779d-ec1
 - Update to commit 900779d8eb0eed701fd7b5b610f46666dd7c106e

* Tue Dec 16 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^15.git.c337a34-ec1
 - Update to commit c337a344a89becb9980eeef10ca42795dc6b94ec

* Sun Dec 14 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^14.git.fa6b086-ec1
 - Update to commit fa6b0864c7226ca0154e2acf8f145bd86733f3ed

* Sat Dec 13 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^13.git.1a70f10-ec1
 - Update to commit 1a70f104683eda0f265019b8cb2a397ecc04e5ef

* Fri Dec 12 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^12.git.21eb344-ec1
 - Update to commit 21eb344f2fd38a2e999706bcdcb0b3cc38cfd752

* Thu Dec 11 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^11.git.4628ac8-ec1
 - Update to commit 4628ac8618b8621d057789a373581f3b1cdf2452

* Thu Dec 11 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^10.git.5c68150-ec1
 - Update to commit 5c68150ff75e2f3d44fd3695d8efa6f738d56b0c

* Tue Dec 09 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^10.git.6cec53d-ec1
 - Update to commit 6cec53d975a79ababe4b8965ce04e7b96903dd1b

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^9.git.0118eaf-ec1
 - Update to commit 0118eaff27d0d9637e4f4b53e114cdab381b480c

* Fri Dec 05 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^8.git.1855e5e-ec1
 - Update to commit 1855e5e5209abdac3f5d33a1fc50981f6ae709f4

* Thu Dec 04 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^7.git.36f23aa-ec1
 - Update to commit 36f23aa729036d51a093c9dbc724135c5c794f5c

* Wed Dec 03 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^6.git.32b79cd-ec1
 - Update to commit 32b79cd69084c19d7057f327c70638e09bc43392

* Mon Dec 01 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^5.git.8b2f6b9-ec1
 - Update to commit 8b2f6b9a649f5a44bfeea83033ea9bdf8c8fa3ac

* Sun Nov 30 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^4.git.add6fe4-ec1
 - Update to commit add6fe452a28f4dd69d467623e21f3e5817f4dfe

* Fri Nov 28 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^3.git.fc848a4-ec1
 - Update to commit fc848a41bf709542794e963159c2841f44759574

* Thu Nov 27 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^2.git.d1db9d2-ec1
 - Update to commit d1db9d290bb87cb01401e811b7cac3dbb2375eae

* Sun Nov 23 2025 Lachlan Marie <lchlnm@pm.me> - 2.7.1^1.git.1925f04-ec1
 - Update to commit 1925f04435062fa64689e782b481275227914820
