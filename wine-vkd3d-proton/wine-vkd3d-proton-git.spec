# _libdir was restructured in F42 wine package to support a directory/symlink replacement
%global _libdir %{_libdir}/wine-wow64

%global bumpver 12
%global tag 3.1

%global commit 55efc5324aec1c94387540d77df352a4f0435be3
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global debug_package %{nil}

%global winepedir aarch64-windows

%global __brp_llvm_compile_lto_elf %nil
%global __brp_strip_lto %nil
%global __brp_strip_static_archive %nil

Name:           wine-vkd3d-proton-git
Version:        %{tag}^%{bumpver}.git.%{shortcommit}
Release:        ec1%{?dist}
Summary:        Vulkan-based implementation of D3D12 for Wine (ARM64EC)

Conflicts:      wine-vkd3d-proton
Provides:       wine-vkd3d-proton = %{version}-%{release}

License:        LGPL-2.1-or-later AND MIT
URL:            https://github.com/HansKristian-Work/vkd3d-proton
Source0:        https://github.com/HansKristian-Work/vkd3d-proton/archive/%{commit}/vkd3d-proton-%{shortcommit}.tar.gz
Source1:        https://github.com/bylaws/llvm-mingw/releases/download/20250920/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64.tar.xz
Patch0:         wine-vkd3d-proton-honeykrisp-occlusion-pool.patch
Patch1:         wine-vkd3d-proton-scrgb-srgb-fallback.patch


%{lua:
local externals = {
  { name="SPIRV-Headers", ref="f88a2d7", owner="KhronosGroup", paths={"khronos/SPIRV-Headers"} },
  { name="SPIRV-Headers", ref="f6f78c7", owner="KhronosGroup", paths={"subprojects/dxil-spirv/third_party/spirv-headers"} },
  { name="Vulkan-Headers", ref="ee2ec5f", owner="KhronosGroup", paths={"khronos/Vulkan-Headers"} },
  { name="dxil-spirv", ref="7ce4a2d", owner="HansKristian-Work", paths={"subprojects/dxil-spirv"} },
  { name="dxbc-spirv", ref="ffb2ce3", owner="doitsujin", paths={"subprojects/dxil-spirv/subprojects/dxbc-spirv"} },
  { name="SPIRV-Headers", ref="c8ad050", owner="KhronosGroup", paths={"subprojects/dxil-spirv/subprojects/dxbc-spirv/submodules/spirv_headers"} },
}

local seen = {}
for i, s in ipairs(externals) do
  print(string.format("Source%d: https://github.com/%s/%s/archive/%s/%s-%s.tar.gz", 100 + i, s.owner, s.name, s.ref, s.name, s.ref).."\n")
  if not seen[s.name] then
    print(string.format("Provides: bundled(%s) = 0", s.name).."\n")
    seen[s.name] = true
  end
end

function print_setup_externals()
  for i, s in ipairs(externals) do
    for _, path in ipairs(s.paths) do
      print(string.format("mkdir -p %s", path).."\n")
      print(string.format("tar -xzf %s --strip-components=1 -C %s", rpm.expand("%{SOURCE"..(100 + i).."}"), path).."\n")
    end
  end
end
}

BuildRequires:  meson
BuildRequires:  glslang
BuildRequires:  wine-devel

Requires(pre):  vulkan-tools

Requires:       wine-core(wow64-libdir)
Requires:       wine-dxvk-dxgi
Requires:       vulkan-loader

Requires(posttrans):   %{_sbindir}/alternatives wine-core
Requires(preun):       %{_sbindir}/alternatives

ExclusiveArch:  aarch64

%description
%{summary}

%prep
%autosetup -n vkd3d-proton-%{commit} -a1 -p1
%{lua: print_setup_externals()}

cat << EOF > build-arm64ec.txt
[binaries]
ar = 'arm64ec-w64-mingw32-ar'
c = 'arm64ec-w64-mingw32-gcc'
cpp = 'arm64ec-w64-mingw32-g++'
ld = 'arm64ec-w64-mingw32-ld'
windres = 'arm64ec-w64-mingw32-windres'
widl = 'arm64ec-w64-mingw32-widl'
strip = 'arm64ec-w64-mingw32-strip'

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
widl = 'i686-w64-mingw32-widl'
strip = 'i686-w64-mingw32-strip'

[host_machine]
system = 'windows'
cpu_family = 'x86'
cpu = 'i686'
endian = 'little'
EOF


%build
%undefine _auto_set_build_flags

export CFLAGS="-DNDEBUG -O2 -fno-lto"
export CXXFLAGS="${CFLAGS}"
export LDFLAGS="-Wl,--gc-sections -fno-lto"
export PATH="$PWD/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64/bin:$PATH"
%meson --cross-file build-arm64ec.txt --buildtype=release -Denable_tests=false
%meson_build
meson setup --cross-file build-i686.txt --buildtype=release -Denable_tests=false build-i686
meson compile -C build-i686 %{?_smp_mflags}


%install
mkdir -p %{buildroot}%{_libdir}/wine/%{winepedir} %{buildroot}%{_libdir}/wine/i386-windows
for dll in d3d12 d3d12core; do
    install -p -m 644 %{_vpath_builddir}/libs/$dll/$dll.dll %{buildroot}%{_libdir}/wine/%{winepedir}/vkd3d-proton-$dll.dll
    winebuild --builtin %{buildroot}%{_libdir}/wine/%{winepedir}/vkd3d-proton-$dll.dll
    install -p -m 644 build-i686/libs/$dll/$dll.dll %{buildroot}%{_libdir}/wine/i386-windows/vkd3d-proton-$dll.dll
    winebuild --builtin %{buildroot}%{_libdir}/wine/i386-windows/vkd3d-proton-$dll.dll
done

%posttrans
if vulkaninfo |& grep "ERROR_INITIALIZATION_FAILED\|ERROR_SURFACE_LOST_KHR\|Vulkan support is incomplete" > /dev/null; then
    prio=5
else
    prio=20
fi
%{_sbindir}/alternatives --install %{_libdir}/wine/%{winepedir}/d3d12.dll 'wine-d3d12%{?_isa}' %{_libdir}/wine/%{winepedir}/vkd3d-proton-d3d12.dll $prio \
    --slave %{_libdir}/wine/%{winepedir}/d3d12core.dll 'wine-d3d12core%{?_isa}' %{_libdir}/wine/%{winepedir}/vkd3d-proton-d3d12core.dll
%{_sbindir}/alternatives --install %{_libdir}/wine/i386-windows/d3d12.dll 'wine-d3d12(x86-32)' %{_libdir}/wine/i386-windows/vkd3d-proton-d3d12.dll $prio \
    --slave %{_libdir}/wine/i386-windows/d3d12core.dll 'wine-d3d12core(x86-32)' %{_libdir}/wine/i386-windows/vkd3d-proton-d3d12core.dll

%postun
%{_sbindir}/alternatives --remove 'wine-d3d12%{?_isa}' %{_libdir}/wine/%{winepedir}/vkd3d-proton-d3d12.dll
%{_sbindir}/alternatives --remove 'wine-d3d12(x86-32)' %{_libdir}/wine/i386-windows/vkd3d-proton-d3d12.dll

%files
%license LICENSE COPYING
%doc README.md
%{_libdir}/wine/%{winepedir}/vkd3d-proton-d3d12.dll
%{_libdir}/wine/%{winepedir}/vkd3d-proton-d3d12core.dll
%{_libdir}/wine/i386-windows/vkd3d-proton-d3d12.dll
%{_libdir}/wine/i386-windows/vkd3d-proton-d3d12core.dll

%changelog
* Thu Dec 03 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^12.git.55efc53-ec1
- Update to commit 55efc5324aec1c94387540d77df352a4f0435be3

* Tue Dec 01 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^11.git.020fc94-ec1
- Update to commit 020fc9441762f67a4176b702f47bfbf7a1972bb4

* Thu Nov 26 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^10.git.71cae09-ec1
- Update to commit 71cae091b06571e51446cf2a937f0b04c237c04d

* Wed Nov 25 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^9.git.ec20719-ec1
- Update to commit ec20719452e916baa2b9e69f33f18de4561a8313

* Tue Nov 24 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^8.git.30b0eb9-ec1
- Update to commit 30b0eb9bc12dc9f40e1a33a2be8c87cf0846447b

* Sat Nov 21 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^7.git.cae8353-ec1
- Update to commit cae8353ed7959c448ac976342052de1ec2b81715

* Fri Nov 20 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^6.git.3b5dd10-ec1
- Update to commit 3b5dd10106b61f6d74d2e4b6fb3022c0d9682c7f

* Thu Nov 19 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^5.git.d6659d8-ec1
- Update to commit d6659d8b9061b7a87128e75127e451710f8603b2

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^4.git.bfdb811-ec1
- Update to commit bfdb811c6d7ccd8c6151f19532654b063a6631f2

* Tue Nov 17 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^3.git.f2963ee-ec1
- Update to commit f2963ee23c2a392d72c1e383128129b92e53df25

* Sat Nov 14 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^2.git.5b1089c-ec1
- Update to commit 5b1089c89dbc5cb9f662650feb60d2d3df3e55ca

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^1.git.db5628e-ec1
- Update to commit db5628e2af7989fcb46ca9978b51e7859f1d9eef
- Update dxil-spirv
- Rebase scRGB fallback patch

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 3.1^0.git.4522cc1-ec1
- Initial package

