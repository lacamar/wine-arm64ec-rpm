%global bumpver 1
%global tag 3.2

%global commit 66b1e81aae935fab232fffc28bc984f35e5c3a5d
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global debug_package %{nil}

%global __brp_llvm_compile_lto_elf %nil
%global __brp_strip_lto %nil
%global __brp_strip_static_archive %nil

Name:           wine-d7vk-git
Version:        %{tag}^%{bumpver}.git.%{shortcommit}
Release:        ec1%{?dist}
Summary:        Vulkan-based implementation of D3D7, 6, 5 and 3 for Wine

Conflicts:      wine-d7vk
Provides:       wine-d7vk = %{version}-%{release}

License:        zlib AND MIT
URL:            https://github.com/WinterSnowfall/d7vk
Source0:        https://github.com/WinterSnowfall/d7vk/archive/%{commit}/d7vk-%{shortcommit}.tar.gz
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
  print(string.format("Provides: bundled(%s) = %s", (s.package or s.name), (s.version or "0")).."\n")
end

function print_setup_externals()
  for i, s in ipairs(externals) do
    si = 100 + i
    print(string.format("mkdir -p %s", (s.path or s.name)).."\n")
    print(string.format("tar -xzf %s --strip-components=1 -C %s", rpm.expand("%{SOURCE"..si.."}"), (s.path or s.name)).."\n")
  end
end
}


BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  glslang
BuildRequires:  meson

Requires:       vulkan-loader
Requires:       wine-dxvk-d3d9

ExclusiveArch:  aarch64

%description
D7VK proxies Direct3D 7/6/5/3 to DXVK's D3D9 backend on top of Wine's DirectDraw.

Wine's ddraw.dll must stay in place: copy %{_datadir}/d7vk/x32/ddraw.dll
next to the game executable and set a "native, builtin" override for ddraw.
Only 32-bit: the D3D7-era code uses SSE intrinsics that ARM64EC lacks.

%prep
%autosetup -n d7vk-%{commit} -a1 -p1
%{lua: print_setup_externals()}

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
%undefine _auto_set_build_flags

export CFLAGS="-DNDEBUG -fPIC -O2 -pthread -fno-strict-aliasing -fno-stack-protector -fno-lto"
export CXXFLAGS="${CFLAGS} -fpermissive"
export LDFLAGS="-fPIC -Wl,--sort-common -Wl,--gc-sections -Wl,-O1 -fno-lto"
export PATH="$PWD/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64/bin:$PATH"
meson setup --cross-file build-i686.txt --buildtype=release -Dbuild_id=true \
    -Denable_dxgi=false -Denable_d3d11=false -Denable_d3d10=false -Denable_d3d8=false \
    build-i686
meson compile -C build-i686 %{?_smp_mflags}


%install
install -Dpm 644 $(find build-i686/src/ddraw -name ddraw.dll) %{buildroot}%{_datadir}/d7vk/x32/ddraw.dll


%files
%license LICENSE
%doc README.md
%{_datadir}/d7vk/

%changelog
* Thu Dec 03 2026 Lachlan Marie <lchlnm@pm.me> - 3.2^1.git.66b1e81-ec1
- Update to commit 66b1e81aae935fab232fffc28bc984f35e5c3a5d

* Tue Dec 01 2026 Lachlan Marie <lchlnm@pm.me> - 3.2^0.git.5850fb2-ec1
- Update to 3.2

* Mon Nov 30 2026 Lachlan Marie <lchlnm@pm.me> - 2.5^1.git.5850fb2-ec1
- Update to commit 5850fb20f073e8d0ad0062d5f9895d25769e59dd

* Sun Nov 22 2026 Lachlan Marie <lchlnm@pm.me> - 2.5^0.git.9fb6a2d-ec1
- Update to 2.5

* Sat Nov 21 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^9.git.9c2e924-ec1
- Update to commit 9c2e9247a2fdcbf9ac04838aadfa292e76eaf305

* Fri Nov 20 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^8.git.ed9a4f2-ec1
- Update to commit ed9a4f2a0ebbcfc39eef6aa4a3225ae433bcbefd

* Thu Nov 19 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^7.git.26b49a4-ec1
- Update to commit 26b49a48dc254010beb4b5f47da369415979e75a

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^6.git.3aaaed3-ec1
- Update to commit 3aaaed3021852f05f4b3870e0d3768c1f2dacfb4

* Tue Nov 17 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^5.git.730f00b-ec1
- Update to commit 730f00bbe61740c6baa586a280137b94b82f15c7

* Sun Nov 15 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^4.git.5346089-ec1
- Update to commit 5346089cecacf94b1eb459ac3d404c3b76131b89

* Sat Nov 14 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^3.git.2502472-ec1
- Update to commit 25024721d9cfbaa732b8d8a34c1594129fc9aee6

* Sat Nov 14 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^2.git.80e45d8-ec1
- Update to commit 80e45d897d7c7ea1db085b87acefbb45c1bfb1ff

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^1.git.635f4c7-ec1
- Update to commit 635f4c79c366a80c15cbfa71d69e4f1ab51aad00
- Update dxbc-spirv

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 2.4^0.git.321d63a-ec1
- Initial package

