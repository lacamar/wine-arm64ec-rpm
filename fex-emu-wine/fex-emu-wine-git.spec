# _libdir was restructured in F42 wine package to support a directory/symlink replacement
%global _libdir %{_libdir}/wine-wow64

%global srcname FEX
%global tag 2611

%global bumpver 16

%global commit efe2bb7c63733a9b8682913441e592119a0d3863
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global forgeurl https://github.com/FEX-Emu/FEX
%undefine _hardened_build
%undefine _auto_set_build_flags

%global fex_ldflags -Wl,--gc-sections -static
%global fex_cflags -O3 -g -pipe -Wall -Wextra

%global __provides_exclude_from ^%{_libdir}/wine/.*$

Name:       fex-emu-wine-git
Version:    %{tag}^%{bumpver}.git.%{shortcommit}
Release:    3%{?dist}
Summary:    FEX DLLs for enabling Wine's ARM64EC support

# FEX itself is MIT, see below for the bundled libraries
%global fex_license MIT AND Apache-2.0 AND BSD-3-Clause AND GPL-2.0-only
License:    %{fex_license}
URL:        https://fex-emu.com
Source0:    https://github.com/FEX-Emu/FEX/archive/%{commit}/FEX-%{shortcommit}.tar.gz

Source100:  https://github.com/bylaws/llvm-mingw/releases/download/20250920/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64.tar.xz

%{lua:
local externals = {
  { name="cpp-optparse", ref="9f94388", owner="Sonicadvance1", path="../Source/Common/cpp-optparse", license="MIT" },
  { name="Catch2", ref="b3fb4b9", owner="catchorg", version="3.11.0", license="BSL-1.0" },
  { name="Vulkan-Headers", ref="ee2ec5f", owner="KhronosGroup", package="vulkan-headers", version="1.4.362", license="Apache-2.0" },
  { name="drm-headers", ref="3e49836", owner="FEX-Emu", package="kernel", version="6.13", license="GPL-2.0-only" },
  { name="fmt", ref="c07e2aa", owner="fmtlib", path="fmt", version="12.2.1" },
  { name="jemalloc", ref="8436195", owner="FEX-Emu", path="jemalloc_glibc", version="5.3.0", license="MIT" },
  { name="range-v3", ref="ca1388f", owner="ericniebler", license="MIT" },
  { name="rpmalloc", ref="ed22744", owner="FEX-Emu", license="0BSD" },
  { name="tracy", ref="650c98e", owner="wolfpld", license="BSD-2-Clause" },
  { name="unordered_dense", ref="3234af2", owner="martinus", version="4.8.1", license="MIT" },
  { name="vixl", ref="6561d40", owner="FEX-Emu", license="BSD-3-Clause" },
  { name="xxhash", ref="e626a72", owner="Cyan4973", path="xxhash", version="0.8.3",  license="BSD-2-Clause" },
  { name="zydis", ref="9bfadd6", owner="zyantific", version="4.1.1",  license="MIT" },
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
    print(string.format("mkdir -p External/%s", (s.path or s.name)).."\n")
    print(string.format("tar -xzf %s --strip-components=1 -C External/%s", rpm.expand("%{SOURCE"..si.."}"), (s.path or s.name)).."\n")
    ::continue2::
  end
end
}


Patch100:       fex-emu-wine-git-host-page-size.patch
Patch101:       fex-emu-wine-git-smc-untrap-host-page.patch
Patch102:       fex-emu-wine-git-callback-code-buffer.patch
Patch103:       fex-emu-wine-smc-untrappable-host-page.patch
Patch104:       fex-emu-wine-git-precise-faults.patch
Patch105:       fex-emu-wine-git-suspend-backedge.patch
Patch106:       fex-emu-wine-git-dispatcher-rethrow.patch
Patch107:       fex-emu-wine-git-setflags-branchless.patch


BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  git-core
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  llvm-devel
BuildRequires:  ninja-build
BuildRequires:  python3
%ifarch %{arm64}
BuildRequires:  python3-setuptools
%endif
BuildRequires:  sed
BuildRequires:  systemd-rpm-macros
%if %{with check}
BuildRequires:  nasm
BuildRequires:  python3-clang
%endif

BuildRequires:  catch2-devel
BuildRequires:  fmt-devel
BuildRequires:  libepoxy-devel
BuildRequires:  SDL2-devel
BuildRequires:  xxhash-devel
%ifarch %{x86_64}
BuildRequires:  xbyak-devel
%endif
BuildRequires:  alsa-lib-devel
BuildRequires:  clang-devel
BuildRequires:  libdrm-devel
BuildRequires:  libglvnd-devel
BuildRequires:  libX11-devel
BuildRequires:  libXrandr-devel
BuildRequires:  openssl-devel
BuildRequires:  wayland-devel
BuildRequires:  zlib-devel

Requires:       systemd-udev

Conflicts:      fex-emu-wine
Provides:       fex-emu-wine


%description
FEX-Emu DLLs that allow for ARM64EC support on aarch64 hosts running wine.


%prep
%setup -q -n %{srcname}-%{commit}

%patch -P 100 -p1
%patch -P 101 -p1
%patch -P 102 -p1
%patch -P 103 -p1
%patch -P 104 -p1
%patch -P 105 -p1
%patch -P 106 -p1
%patch -P 107 -p1

# Unpack bundled libraries
%{lua: print_setup_externals()}



tar -xJf %{SOURCE100} -C %{_builddir}


%build
export CFLAGS="%{fex_cflags}"
export CXXFLAGS="$CFLAGS"
export LDFLAGS="%{fex_ldflags}"
export PATH="%{_builddir}/llvm-mingw-20250920-ucrt-ubuntu-22.04-aarch64/bin:$PATH"

mkdir build-arm64ec && pushd build-arm64ec

cmake -DCMAKE_C_FLAGS="$CFLAGS" -DCMAKE_CXX_FLAGS="$CFLAGS" \
  -GNinja \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir}/wine/aarch64-windows \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_TOOLCHAIN_FILE=../Data/CMake/toolchain_mingw.cmake \
  -DENABLE_LTO=False \
  -DTUNE_CPU=none \
  -DMINGW_TRIPLE=arm64ec-w64-mingw32 \
  -DBUILD_TESTING=False \
  -DENABLE_JEMALLOC_GLIBC_ALLOC=False \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  ..
sed -i 's/arm64ec-w64-mingw32-dlltool/llvm-dlltool -m arm64ec/g' build.ninja
ninja
popd

mkdir build-wow64 && pushd build-wow64
cmake -DCMAKE_C_FLAGS="$CFLAGS" -DCMAKE_CXX_FLAGS="$CFLAGS" \
  -GNinja \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir}/wine/aarch64-windows \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_TOOLCHAIN_FILE=../Data/CMake/toolchain_mingw.cmake \
  -DENABLE_LTO=False \
  -DTUNE_CPU=none \
  -DMINGW_TRIPLE=aarch64-w64-mingw32 \
  -DBUILD_TESTING=False \
  -DENABLE_JEMALLOC_GLIBC_ALLOC=OFF \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  ..
sed -i 's/aarch64-w64-mingw32-dlltool/llvm-dlltool -m arm64/g' build.ninja
ninja
popd

mkdir build-unixlib && pushd build-unixlib
LDFLAGS="-Wl,--gc-sections" \
cmake -GNinja \
  -DCMAKE_C_COMPILER=/usr/bin/clang \
  -DCMAKE_CXX_COMPILER=/usr/bin/clang++ \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir}/wine/aarch64-unix \
  ../Source/Windows/UnixLib
ninja
popd

%install
rm -rf %{buildroot}

pushd build-arm64ec
DESTDIR=%{buildroot} ninja install
popd

pushd build-wow64
DESTDIR=%{buildroot} ninja install
popd

pushd build-unixlib
DESTDIR=%{buildroot} ninja install
popd

rm -rf %{buildroot}/usr/include
rm -rf %{buildroot}/usr/share

%files
%define debug_package %{nil}
%license LICENSE
%doc Readme.md docs

%{_libdir}/wine/aarch64-windows/libarm64ecfex.dll
%{_libdir}/wine/aarch64-windows/libwow64fex.dll
%{_libdir}/wine/aarch64-unix/libarm64ecfex.so
%{_libdir}/wine/aarch64-unix/libwow64fex.so
%{_bindir}/FEXOfflineCompiler32.exe
%{_bindir}/FEXOfflineCompiler64.exe


%changelog
* Thu Dec 03 2026 Lachlan Marie <lchlnm@pm.me> - 2611^16.git.efe2bb7-3
- Update to commit efe2bb7c63733a9b8682913441e592119a0d3863

* Tue Dec 01 2026 Lachlan Marie <lchlnm@pm.me> - 2611^15.git.fa9dac9-3
- Update to commit fa9dac95e4694b38c07cda9f16e3ff2a426f02a2

* Sat Nov 28 2026 Lachlan Marie <lchlnm@pm.me> - 2611^14.git.d663eb8-3
- Update to commit d663eb8ed82f76b40a20d35b886f17e9f5b067a0

* Fri Nov 27 2026 Lachlan Marie <lchlnm@pm.me> - 2611^13.git.a92baf0-3
- Update to commit a92baf0738319a01fe85b82ca02f9b2d5a221d5a

* Fri Nov 27 2026 Lachlan Marie <lchlnm@pm.me> - 2611^12.git.2498816-3
- Update to commit 2498816b307ee341e3af9056e19fcdb54e1c3f3a

* Thu Nov 26 2026 Lachlan Marie <lchlnm@pm.me> - 2611^11.git.3ee2539-3
- Update to commit 3ee25399232a6431c77c6314c437ea523ec29d0c

* Wed Nov 25 2026 Lachlan Marie <lchlnm@pm.me> - 2611^10.git.63b8e0b-3
- Update to commit 63b8e0b76677d073dd278695fccc1e94f0c984f8

* Tue Nov 24 2026 Lachlan Marie <lchlnm@pm.me> - 2611^9.git.0e911b1-3
- Update to commit 0e911b1a712202f3c6b1b4c84cba87e943519cdb

* Tue Nov 24 2026 Lachlan Marie <lchlnm@pm.me> - 2611^8.git.95d69be-3
- Rebase callback-code-buffer patch

* Mon Nov 23 2026 Lachlan Marie <lchlnm@pm.me> - 2611^8.git.95d69be-2
- Update to commit 95d69be58b697a72dadd7fe6c11faeba4eb402a0

* Sun Nov 22 2026 Lachlan Marie <lchlnm@pm.me> - 2611^7.git.53e1484-2
- Update to commit 53e148474caff8a8eae50e66a9da643da232b3d9

* Sat Nov 21 2026 Lachlan Marie <lchlnm@pm.me> - 2611^6.git.bce85d9-2
- Update to commit bce85d9941b2d37755f3b44a4f6e178617d94fba

* Fri Nov 20 2026 Lachlan Marie <lchlnm@pm.me> - 2611^5.git.cfc74fe-2
- Update to commit cfc74fe80fdd9082119144b818964ede1feab78a

* Wed Nov 18 2026 Lachlan Marie <lchlnm@pm.me> - 2611^4.git.be66e03-2
- Update to commit be66e03d65217f53a7a2e5af46473cc9a79ce3f8

* Mon Nov 16 2026 Lachlan Marie <lchlnm@pm.me> - 2611^3.git.8e95a99-2
- Update to commit 8e95a994a014b0e68fa38b7bf17d84987102e374

* Mon Nov 16 2026 Lachlan Marie <lchlnm@pm.me> - 2611^2.git.ea43314-2
- Update to commit ea43314f040633c76fb5891ff31d8a7c3dc533b8

* Sun Nov 08 2026 Lachlan Marie <lchlnm@pm.me> - 2611^1.git.388fd9c-2
- Update to commit 388fd9cf409dbd3da43dcac5cb9fc11e109f9630

* Thu Nov 05 2026 Lachlan Marie <lchlnm@pm.me> - 2611^0.git.8f92e80-2
- Update to commit 8f92e80dccd043e5f9e2cec1be69f5168562eab9
- Update rpmalloc, vixl
- Rebase host-page-size, smc-untrappable patches

* Fri Oct 30 2026 Lachlan Marie <lchlnm@pm.me> - 2610^3.git.d321f49-2
- Update to commit d321f49fb5551b7e7ad0e09eee73940bf236e370

* Thu Oct 29 2026 Lachlan Marie <lchlnm@pm.me> - 2610^2.git.fb48e2d-2
 - Update to commit fb48e2d19de4bd49bbc66d42242609357883a302
 - Rebase dispatcher-rethrow patch
 - Rebase precise-faults patch

* Fri Oct 16 2026 Lachlan Marie <lchlnm@pm.me> - 2610^1.git.5285020-2
 - Update to commit 5285020de0b30dbdae7b44d0d83541af2d13d002

* Sat Oct 10 2026 Lachlan Marie <lchlnm@pm.me> - 2610^0.git.14c9268-2
- Branch-free SetFlagsFromCompactedEFLAGS

* Wed Oct 07 2026 Lachlan Marie <lchlnm@pm.me> - 2610^0.git.14c9268-1
- Update to 14c9268 (2610)

* Tue Oct 06 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^5.git.79a7afe-9
- Use live guest regs for dispatcher faults

* Sun Oct 04 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^5.git.79a7afe-8
- Retrap SMC host pages after RWX neighbour commits

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^5.git.79a7afe-7
- Move to wine-wow64 libdir

* Sat Oct 03 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^5.git.79a7afe-6
- Update to commit 79a7afe7e1424ef1e2b4e8ab66aaeb6dda76a059

* Fri Oct 02 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^4.git.0df84d3-5
- Update to commit 0df84d3844bcdb87bb7d3f5b8fb0959cd009c038
- Rebase callback code buffer patch

* Tue Sep 29 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^3.git.59f85d6-4
 - Suspend check on loop back-edges

* Sat Sep 26 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^3.git.59f85d6-3
 - Update to commit 59f85d6b7df4eb053d2cc1b9d33411b4f31bfbaa

* Sat Sep 26 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^2.git.e2f973f-3
 - fix divide-by-zero check reusing the divisor across a block split (corrupted divisions)

* Sat Sep 26 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^2.git.e2f973f-2
 - fix stale code in RWX pages sharing a host page with writable data
 - fix ARM64EC deadlock in full SMC validation
 - precise fault RIP for absolute/relocated operands, divide-by-zero exceptions
 - keep RSP unchanged when a POP to memory faults

* Wed Sep 23 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^2.git.e2f973f-1
 - Update to commit e2f973fe931e6dc2ce523795e51ca1ac3ca85816

* Tue Sep 22 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^1.git.08f451d-1
 - Update to commit 08f451d3bce62a68aa6307dced5a8eaeb85c39bc

* Tue Sep 22 2026 Lachlan Marie <lchlnm@pm.me> - 2609.1^0.git.64a6da9-1
 - Update to 2609.1

* Mon Sep 21 2026 Lachlan Marie <lchlnm@pm.me> - 2609^2.git.177542e-1
 - Update to commit 177542e673b1f7d2179307c176ac8dd696784bed

* Mon Sep 21 2026 Lachlan Marie <lchlnm@pm.me> - 2609^1.git.48d7175-1
 - Update to commit 48d71752e2a363d5535181f803b0b0e9666c1825
 - Add host page size and SMC host page patches
 - Refresh bundled externals

* Sun Sep 06 2026 Lachlan Marie <lchlnm@pm.me> - 2608^29.git.a77d00a-4
 - Update to commit a77d00acaefe80ae5feccc4720bb0e7305ec2bb4

* Sat Sep 05 2026 Lachlan Marie <lchlnm@pm.me> - 2608^28.git.abec314-4
 - Update to commit abec31472099927cecf5a86f54c6a3c4ac032ba1

* Fri Sep 04 2026 Lachlan Marie <lchlnm@pm.me> - 2608^27.git.7187bc0-4
 - Update to commit 7187bc0e598f401c4839bbce3f2bfe93ee30ca3f

* Fri Sep 04 2026 Lachlan Marie <lchlnm@pm.me> - 2608^26.git.7052f91-4
 - Update to commit 7052f91495ed7ba87091fac5cb825b7ef133f771

* Wed Sep 02 2026 Lachlan Marie <lchlnm@pm.me> - 2608^25.git.511c45c-4
 - Update to commit 511c45c4c63ae2958027ca7bfdb88cea457afceb

* Wed Sep 02 2026 Lachlan Marie <lchlnm@pm.me> - 2608^24.git.5a68359-4
 - Update to commit 5a68359f37bd0780c9fc4bcb264002710521ba8d

* Tue Sep 01 2026 Lachlan Marie <lchlnm@pm.me> - 2608^23.git.433091c-4
 - Update to commit 433091c32645cedfae869f793d23a7037a67dd40

* Mon Aug 31 2026 Lachlan Marie <lchlnm@pm.me> - 2608^22.git.ef5439e-4
 - Update to commit ef5439e5ae9af9ce658b61eb414800eefdce72a4

* Mon Aug 31 2026 Lachlan Marie <lchlnm@pm.me> - 2608^21.git.73dc3b3-4
 - Update to commit 73dc3b3eddaf72745c743fe8ec76ed66f87636dc

* Sat Aug 29 2026 Lachlan Marie <lchlnm@pm.me> - 2608^20.git.98964c5-4
 - Update to commit 98964c552773b374676610776357a030a6825e53

* Fri Aug 28 2026 Lachlan Marie <lchlnm@pm.me> - 2608^19.git.fd180a1-4
 - Update to commit fd180a16d325dda21a04164f0664a0d177729810

* Thu Aug 27 2026 Lachlan Marie <lchlnm@pm.me> - 2608^18.git.62c9c13-4
 - Update to commit 62c9c130c4fb92960dfb1bdc301e168717abceb9

* Thu Aug 27 2026 Lachlan Marie <lchlnm@pm.me> - 2608^17.git.0814780-4
 - Update to commit 0814780c2f957a4d98cbe9c8c57f770b3f38f640

* Tue Aug 25 2026 Lachlan Marie <lchlnm@pm.me> - 2608^16.git.7614e48-4
 - Update to commit 7614e48322df593c5f787240f640e5d3dcb8d208

* Tue Aug 25 2026 Lachlan Marie <lchlnm@pm.me> - 2608^15.git.22498dc-4
 - Update to commit 22498dc87118c00e06452adeb0e9b9db6d1e2f84

* Sun Aug 23 2026 Lachlan Marie <lchlnm@pm.me> - 2608^14.git.af9b438-4
 - Update to commit af9b438eec342e0fadbf11e0c34664397c554dcc

* Fri Aug 21 2026 Lachlan Marie <lchlnm@pm.me> - 2608^13.git.bc69693-4
 - Update to commit bc69693b6c9a57eac99640fc1ed613e710bbfb32

* Fri Aug 21 2026 Lachlan Marie <lchlnm@pm.me> - 2608^12.git.f50279a-4
 - Update to commit f50279a2e7e7f69075582c1d29f99b821866e846

* Mon Aug 17 2026 Lachlan Marie <lchlnm@pm.me> - 2608^11.git.73ab3bc-4
 - Update to commit 73ab3bc56db3180485c186ef5b4d37fe3215ccf9

* Fri Aug 14 2026 Lachlan Marie <lchlnm@pm.me> - 2608^10.git.f3ab82a-4
 - Update to commit f3ab82a73fb48271ee12a882c98bc5d823a2b4d1

* Thu Aug 13 2026 Lachlan Marie <lchlnm@pm.me> - 2608^9.git.71afe47-4
 - Update to commit 71afe476751deac24adabd1adb575fd2337b6e0a

* Tue Aug 11 2026 Lachlan Marie <lchlnm@pm.me> - 2608^8.git.adea3e4-4
 - Update to commit adea3e410f85c04628cf5d93eeda16a8e5ea47d3

* Mon Aug 10 2026 Lachlan Marie <lchlnm@pm.me> - 2608^7.git.f6d20a1-4
 - Update to commit f6d20a1a88f4f1b583857ee548cdfa2e54609271

* Sun Aug 09 2026 Lachlan Marie <lchlnm@pm.me> - 2608^6.git.430846d-4
 - Update to commit 430846d7f2bb3200757fd2259003e72326878651

* Sun Aug 09 2026 Lachlan Marie <lchlnm@pm.me> - 2608^5.git.7966bfb-4
 - Update to commit 7966bfb077c7690a98ac8f4403fabea935f479b4

* Fri Aug 07 2026 Lachlan Marie <lchlnm@pm.me> - 2608^4.git.fd141ed-4
 - Update to commit fd141ed6d721d03062619e4702bca1a0c93b6dd9

* Fri Aug 07 2026 Lachlan Marie <lchlnm@pm.me> - 2608^3.git.92e43c2-4
 - Update to commit 92e43c25d4d74b74081605534ff7fca2fa911465

* Thu Aug 06 2026 Lachlan Marie <lchlnm@pm.me> - 2608^2.git.c171c06-4
 - Update to commit c171c0619207fe9316d107c3e6b839fb3db8554f

* Wed Aug 05 2026 Lachlan Marie <lchlnm@pm.me> - 2608^1.git.9686454-4
 - Update to commit 968645416106cc42b2178d2e0843e7a3bdebf232

* Wed Aug 05 2026 Lachlan Marie <lchlnm@pm.me> - 2608^0.git.e869aa6-4
 - Update to 2608

* Fri Jul 31 2026 Lachlan Marie <lchlnm@pm.me> - 2607^25.git.2fdbff3-4
 - Update to commit 2fdbff3d1c0058b5851b84ae9db2c00d88f02b60

* Tue Jul 28 2026 Lachlan Marie <lchlnm@pm.me> - 2607^24.git.d295d9f-4
 - Update to commit d295d9f08e143fe8258d2a0e07ca480b1d52999c

* Sun Jul 26 2026 Lachlan Marie <lchlnm@pm.me> - 2607^23.git.7a3fdef-4
 - Update to commit 7a3fdefafba15c4856a6e1cbaf0cfdb236369515

* Fri Jul 24 2026 Lachlan Marie <lchlnm@pm.me> - 2607^22.git.d028c79-4
 - Update to commit d028c7942b4b85c73aee11695b9bb011faecef11

* Wed Jul 22 2026 Lachlan Marie <lchlnm@pm.me> - 2607^21.git.f2e35f3-4
 - Update to commit f2e35f336f0b8bb0df979ffe10e7c6ffbd8af89c

* Tue Jul 21 2026 Lachlan Marie <lchlnm@pm.me> - 2607^20.git.a652a58-4
 - Update to commit a652a5811b7056befd139b722bf2e7b74826e571

* Tue Jul 21 2026 Lachlan Marie <lchlnm@pm.me> - 2607^19.git.2464633-4
 - Update to commit 2464633431e3fbeca2050a82fe1149cd47f3ae0e

* Mon Jul 20 2026 Lachlan Marie <lchlnm@pm.me> - 2607^18.git.eb7e02e-4
 - Update to commit eb7e02ea1d2aecaa1d6e98af69ac896481afb91e

* Sun Jul 19 2026 Lachlan Marie <lchlnm@pm.me> - 2607^17.git.58c247b-4
 - Update to commit 58c247b30ce11fb4bb9a81c55c96837c6bed0f3a

* Fri Jul 17 2026 Lachlan Marie <lchlnm@pm.me> - 2607^16.git.aa26a78-4
 - Update to commit aa26a780ed9b80a33a292f4b80703eda7167c249

* Fri Jul 17 2026 Lachlan Marie <lchlnm@pm.me> - 2607^15.git.941f0fb-4
 - Update to commit 941f0fbf8da412e7e16e610da8c59545a6f81fd7

* Fri Jul 17 2026 Lachlan Marie <lchlnm@pm.me> - 2607^14.git.0467d52-4
 - Update to commit 0467d523c0fcb026e74d3b9c0b1181afdabd0790

* Thu Jul 16 2026 Lachlan Marie <lchlnm@pm.me> - 2607^13.git.31c2449-4
 - Update to commit 31c2449d6ebefa399fea9395935ae6d70fa4127e

* Wed Jul 15 2026 Lachlan Marie <lchlnm@pm.me> - 2607^12.git.30f2a7b-4
 - Update to commit 30f2a7b23b86fdb4589a98337369bd92c8dd374f

* Tue Jul 14 2026 Lachlan Marie <lchlnm@pm.me> - 2607^11.git.12e8cf0-4
 - Update to commit 12e8cf008a7ccfea09098d08596d3c21554f113e

* Mon Jul 13 2026 Lachlan Marie <lchlnm@pm.me> - 2607^10.git.192e363-4
 - Update to commit 192e363701b1527481da9f0173290fc4f456240b

* Mon Jul 13 2026 Lachlan Marie <lchlnm@pm.me> - 2607^9.git.46ec279-4
 - Update to commit 46ec2797ffa89f5754d3c42e09850352175c4d13

* Sun Jul 12 2026 Lachlan Marie <lchlnm@pm.me> - 2607^8.git.bc16f90-4
 - Update to commit bc16f902d19051528cd0b6cb14a24cb227f90007

* Sat Jul 11 2026 Lachlan Marie <lchlnm@pm.me> - 2607^7.git.fe6d639-4
 - Update to commit fe6d6397d69ba3a2568c6e1b9d3c8c8acd8890c3

* Sat Jul 11 2026 Lachlan Marie <lchlnm@pm.me> - 2607^6.git.d2f0961-4
 - Update to commit d2f096187ce74ed6f70617b629bdd86b5e55c75d

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 2607^5.git.3370d9a-4
 - Update to commit 3370d9af15ca896e0290c46f7a955196a2e0774b

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 2607^4.git.6cd2a48-4
 - Build and install the Wine unixlibs (libwow64fex.so, libarm64ecfex.so)
   to %%{_libdir}/wine/aarch64-unix

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 2607^4.git.6cd2a48-3
 - Update to commit 6cd2a489102b5615744c899672d2b7447feb0b21

* Thu Jul 09 2026 Lachlan Marie <lchlnm@pm.me> - 2607^3.git.5f2455c-3
 - Update to commit 5f2455c502be7e629b33c96371fd7870c491b63a

* Tue Jul 07 2026 Lachlan Marie <lchlnm@pm.me> - 2607^2.git.dddad1c-3
 - Update to commit dddad1c2caca9925301978bd54919d30c6361700

* Tue Jul 07 2026 Lachlan Marie <lchlnm@pm.me> - 2607^1.git.7a6f0de-3
 - Update to commit 7a6f0def8524501b7eb9bc525bdff37f1a1a2df0

* Mon Jul 06 2026 Lachlan Marie <lchlnm@pm.me> - 2607^0.git.5b91642-3
 - Update to 2607

* Thu Jul 02 2026 Lachlan Marie <lchlnm@pm.me> - 2605^50.git.1db45e2-3
 - Update to commit 1db45e2a70072b8b1b668b3b690b20502ce1a8ce

* Thu Jul 02 2026 Lachlan Marie <lchlnm@pm.me> - 2605^49.git.6bcadde-3
 - Update to commit 6bcadde658fcf8a377bc999b25fa2fe94673c8ec

* Thu Jul 02 2026 Lachlan Marie <lchlnm@pm.me> - 2605^48.git.b9aeccf-3
 - Update to commit b9aeccf13b2d4c6e4fc4f1ba4db860f312e1347c

* Thu Jul 02 2026 Lachlan Marie <lchlnm@pm.me> - 2605^47.git.5d8d052-3
 - Update to commit 5d8d052a77c5e330fecf24e0ad79feb46a49a812

* Wed Jul 01 2026 Lachlan Marie <lchlnm@pm.me> - 2605^46.git.110313e-3
 - Update to commit 110313e7de47233c93ef3c746823a8d6899d5f40

* Wed Jul 01 2026 Lachlan Marie <lchlnm@pm.me> - 2605^45.git.a79c471-3
 - Update to commit a79c471c31d4af6e045068852ff701a89f71fc94

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 2605^44.git.417bd86-3
 - Update to commit 417bd8604cc7fdfe36cc5e36c7e7f59d5d8de811

* Tue Jun 30 2026 Lachlan Marie <lchlnm@pm.me> - 2605^43.git.9f2e982-3
 - Update to commit 9f2e9829449d478cdf13d7bc1f6b0782963b90a2

* Mon Jun 29 2026 Lachlan Marie <lchlnm@pm.me> - 2605^42.git.3e60aa5-3
 - Update to commit 3e60aa5738bfb22757905a9307fcdee3f53b4761

* Mon Jun 29 2026 Lachlan Marie <lchlnm@pm.me> - 2605^41.git.24da43f-3
 - Update to commit 24da43f8239cc8c907b9100f18c8fa94f584acb6

* Sat Jun 27 2026 Lachlan Marie <lchlnm@pm.me> - 2605^40.git.70fe9a4-3
 - Update to commit 70fe9a4405a076803a6d850edf1637118ef253d5

* Sat Jun 27 2026 Lachlan Marie <lchlnm@pm.me> - 2605^39.git.43bd243-3
 - Update to commit 43bd243457332a30dd253b41bd73d061b2f8ebc8

* Sat Jun 27 2026 Lachlan Marie <lchlnm@pm.me> - 2605^38.git.9ac608c-3
 - Update to commit 9ac608ca432e949f768b3a60956b52a7a0500c96

* Fri Jun 26 2026 Lachlan Marie <lchlnm@pm.me> - 2605^37.git.7ae55d7-3
 - Update to commit 7ae55d73c1cc0fa0c0bf984ec4d43e9a5ae32efc

* Fri Jun 26 2026 Lachlan Marie <lchlnm@pm.me> - 2605^36.git.d5be15c-3
 - Update to commit d5be15c90e8a8f1552cca61a964d8f8411fe73a4

* Fri Jun 26 2026 Lachlan Marie <lchlnm@pm.me> - 2605^35.git.3d66be9-3
 - Update to commit 3d66be9e5ae15403387cf37acd62e240e7722fde

* Thu Jun 25 2026 Lachlan Marie <lchlnm@pm.me> - 2605^34.git.ab4e0f6-3
 - Update to commit ab4e0f653a5859f95087675302709b018d47bd94

* Thu Jun 25 2026 Lachlan Marie <lchlnm@pm.me> - 2605^33.git.ad618be-3
 - Update to commit ad618be979477047a3632111a1fa4cc8077bb850

* Wed Jun 24 2026 Lachlan Marie <lchlnm@pm.me> - 2605^32.git.9f195ff-3
 - Update to commit 9f195ff3771907ae5cea603e93f8104c6a9d62f2

* Wed Jun 24 2026 Lachlan Marie <lchlnm@pm.me> - 2605^31.git.27a5f09-3
 - Update to commit 27a5f09185d3c408a3f565eb6467421635a0cf0a

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 2605^30.git.1619374-3
 - Update to commit 161937425206f32b5e5c6605f682cb49224f9ada

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 2605^29.git.37e32fb-3
 - Update to commit 37e32fbcb96159f826c0ca795bea43a734fd76ff

* Tue Jun 23 2026 Lachlan Marie <lchlnm@pm.me> - 2605^28.git.27acbba-3
 - Update to commit 27acbba52eefb1a293e36044af80bf0b14186534

* Mon Jun 22 2026 Lachlan Marie <lchlnm@pm.me> - 2605^27.git.280568d-3
 - Update to commit 280568df2f5429830b32e456f18610d48a04f8d9

* Sun Jun 21 2026 Lachlan Marie <lchlnm@pm.me> - 2605^26.git.34344e5-3
 - Update to commit 34344e576944fa016c376e7e32a71d5f0d33c707

* Sun Jun 21 2026 Lachlan Marie <lchlnm@pm.me> - 2605^25.git.c5880e7-3
 - Update to commit c5880e76180de1927c81769217a5be996305ad6c

* Sat Jun 20 2026 Lachlan Marie <lchlnm@pm.me> - 2605^24.git.f547703-3
 - Update to commit f5477039fa21d2d5a41027f9c89b1e9ebfc3b1e9

* Thu Jun 18 2026 Lachlan Marie <lchlnm@pm.me> - 2605^23.git.ee4794c-3
 - Update to commit ee4794c99e256bcb4fcfc7f884200007990235dc

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 2605^22.git.adad3c2-3
 - Update to commit adad3c27dd32a9bb01f2a67c12d417db11c50ce1

* Wed Jun 17 2026 Lachlan Marie <lchlnm@pm.me> - 2605^21.git.99662b7-3
 - Update to commit 99662b70ffbf24a9ad50f0317f75166e0822f5a4

 - Added FEXOfflineCompiler to installed files

* Sat Jun 13 2026 Lachlan Marie <lchlnm@pm.me> - 2605^20.git.e12bd27-2
 - Update to commit e12bd2710616db6c65544bed4d4005918c51564d

* Fri Jun 12 2026 Lachlan Marie <lchlnm@pm.me> - 2605^19.git.cb01825-2
 - Update to commit cb018257cf86a4fcd274e918307b95526732ed12

* Thu Jun 04 2026 Lachlan Marie <lchlnm@pm.me> - 2605^18.git.e02953d-2
 - Update to commit e02953dc174531551219712df20355dcf4afc089

* Wed Jun 03 2026 Lachlan Marie <lchlnm@pm.me> - 2605^17.git.d848cbb-2
 - Update to commit d848cbbc0f35c5bb535107022cdbc4dfd8331824

* Tue Jun 02 2026 Lachlan Marie <lchlnm@pm.me> - 2605^16.git.a5c3fc4-2
 - Update to commit a5c3fc475145f269f511e9edce9afe28c188651a

* Sat May 30 2026 Lachlan Marie <lchlnm@pm.me> - 2605^15.git.f5fafa5-2
 - Update to commit f5fafa5b969333f964021b12443ba13fbacd620b

* Sat May 30 2026 Lachlan Marie <lchlnm@pm.me> - 2605^14.git.a1071ec-2
 - Update to commit a1071ec01ac4f5afed700a7b987bf6670ef6e639

* Fri May 29 2026 Lachlan Marie <lchlnm@pm.me> - 2605^13.git.5fd917e-2
 - Update to commit 5fd917ec2f54a1fdf980baa4cdf9a67424710ecb

* Tue May 26 2026 Lachlan Marie <lchlnm@pm.me> - 2605^12.git.cae5da5-2
 - Update to commit cae5da57771bb11a6b21c60307e5241a5d5e47b4

* Sun May 24 2026 Lachlan Marie <lchlnm@pm.me> - 2605^11.git.1240a00-2
 - Update to commit 1240a00fa50b48c1b5e0667e2281ba25e08fbd47

* Sat May 23 2026 Lachlan Marie <lchlnm@pm.me> - 2605^10.git.07f7aa3-2
 - Update to commit 07f7aa3c8fce5dcb7497744adc4b0231a7f070ec

* Fri May 22 2026 Lachlan Marie <lchlnm@pm.me> - 2605^9.git.df73e84-2
 - Update to commit df73e84725eba699446a09f11dcda7e0ca936f1f

* Thu May 21 2026 Lachlan Marie <lchlnm@pm.me> - 2605^8.git.bb0d142-2
 - Update to commit bb0d142a65d8515f13f8adf1f82c25bb35ce31e6

* Wed May 20 2026 Lachlan Marie <lchlnm@pm.me> - 2605^7.git.c98cef0-2
 - Update to commit c98cef0da152bc08574fd9c3d05d9a121ae96d51

* Wed May 20 2026 Lachlan Marie <lchlnm@pm.me> - 2605^6.git.e4daea4-2
 - Update to commit e4daea406ed41cd0857e7413c598905ac8e4cf2d

* Tue May 19 2026 Lachlan Marie <lchlnm@pm.me> - 2605^5.git.d4c80d9-2
 - Update to commit d4c80d9094aa1ae19886fd4279af2a0a9ae841f4

* Mon May 18 2026 Lachlan Marie <lchlnm@pm.me> - 2605^4.git.af4da43-2
 - Update to commit af4da43bb896dcf64ad099470d92bba5b11c9656

* Fri May 15 2026 Lachlan Marie <lchlnm@pm.me> - 2605^3.git.ab9a8c6-2
 - Update to commit ab9a8c62ab5f9156adc306564dc55798713fbf5a

* Wed May 13 2026 Lachlan Marie <lchlnm@pm.me> - 2605^2.git.50f4494-2
 - Update to commit 50f44948750c87a71baea24aadc9346f23a1d157

* Tue May 12 2026 Lachlan Marie <lchlnm@pm.me> - 2605^1.git.0d72890-2
 - Update to commit 0d728904829fc6b8550354cb34cca70ea73b7361

* Sat May 09 2026 Lachlan Marie <lchlnm@pm.me> - 2605^0.git.a04b024-2
 - Update to 2605

* Sat May 09 2026 Lachlan Marie <lchlnm@pm.me> - 2604^19.git.1bfb3ae-2
 - Update to commit 1bfb3aefcc190fc69c28786be8b27dd269a8d89e

* Fri May 08 2026 Lachlan Marie <lchlnm@pm.me> - 2604^18.git.e517f32-2
 - Update to commit e517f3259ca37a809c8eaec7a92e872d288b59a9

* Thu May 07 2026 Lachlan Marie <lchlnm@pm.me> - 2604^17.git.ed216c8-2
 - Update to commit ed216c8d4d84ea2ecb140708b759a84a2080711b

* Wed May 06 2026 Lachlan Marie <lchlnm@pm.me> - 2604^16.git.4db2a98-2
 - Update to commit 4db2a98d7ffb7cd99dd01bdeb02895cf4b6587d9

* Tue May 05 2026 Lachlan Marie <lchlnm@pm.me> - 2604^15.git.694e68b-2
 - Update to commit 694e68b8389de608f2471ba9a023e34e814ace65

* Tue May 05 2026 Lachlan Marie <lchlnm@pm.me> - 2604^14.git.47e173e-2
 - Update to commit 47e173e54921fa4f296b29cf7aefb91060217807

* Mon May 04 2026 Lachlan Marie <lchlnm@pm.me> - 2604^13.git.93015a0-2
 - Update to commit 93015a02667835faa9f6fc5b76a70d64f0c8ebd1

* Sun May 03 2026 Lachlan Marie <lchlnm@pm.me> - 2604^12.git.8577399-2
 - Update to commit 85773995e10070d07d302fa725a0e5de1c1b5ad1

* Fri May 01 2026 Lachlan Marie <lchlnm@pm.me> - 2604^11.git.8ab0075-2
 - Update to commit 8ab00758be7bb6a8530e861958397a629b48ab4e

* Thu Apr 30 2026 Lachlan Marie <lchlnm@pm.me> - 2604^10.git.098c4c5-2
 - Update to commit 098c4c57b4a45a108fda1af19c663398ddf75970

* Wed Apr 29 2026 Lachlan Marie <lchlnm@pm.me> - 2604^9.git.821efab-2
 - Update to commit 821efab8aa0b1f056917ff7605c507c443482928

* Tue Apr 28 2026 Lachlan Marie <lchlnm@pm.me> - 2604^8.git.dd145aa-2
 - Update to commit dd145aaa88f58726e159abe0e2614b19fa0fa2e7

* Sun Apr 26 2026 Lachlan Marie <lchlnm@pm.me> - 2604^7.git.7dc1f54-1
 - Update to commit 7dc1f54fb61a25aa9312cd16c2a859524cb0ce5c

* Sat Apr 25 2026 Lachlan Marie <lchlnm@pm.me> - 2604^6.git.4b02c04-1
 - Update to commit 4b02c04afce5055234e212af206c08abd054375f

* Wed Apr 22 2026 Lachlan Marie <lchlnm@pm.me> - 2604^5.git.701555e-1
 - Update to commit 701555e400e6179a7c0074e9869ca0063d225b98

* Tue Apr 21 2026 Lachlan Marie <lchlnm@pm.me> - 2604^4.git.59755ec-1
 - Update to commit 59755ec11551f6ed689cead9f3f0d3b77e815ddf

* Sat Apr 18 2026 Lachlan Marie <lchlnm@pm.me> - 2604^3.git.d41d52b-1
 - Update to commit d41d52b88914a5c3e9a7137cedb122f2f3a244d4

* Thu Apr 16 2026 Lachlan Marie <lchlnm@pm.me> - 2604^2.git.441116e-1
 - Update to commit 441116e1e67df6d0b8f5d21a14349c12754d1bfd

* Wed Apr 15 2026 Lachlan Marie <lchlnm@pm.me> - 2604^1.git.2ea0de9-1
 - Update to commit 2ea0de92f404f100a5d6c2f29d5398b3f5db507c

* Fri Apr 10 2026 Lachlan Marie <lchlnm@pm.me> - 2604^0.git.9681559-1
 - Update to 2604

* Thu Apr 09 2026 Lachlan Marie <lchlnm@pm.me> - 2603^53.git.ce65f53-1
 - Update to commit ce65f5376f73db94b285caf8562d676ddd23679e

* Wed Apr 08 2026 Lachlan Marie <lchlnm@pm.me> - 2603^52.git.0695249-1
 - Update to commit 0695249fc83b14dff3ae1a045019cb9975a3b694

* Sat Apr 04 2026 Lachlan Marie <lchlnm@pm.me> - 2603^51.git.73ffff7-1
 - Update to commit 73ffff7d22aae4b76a428508bba1343c9dc714a8

* Fri Apr 03 2026 Lachlan Marie <lchlnm@pm.me> - 2603^50.git.dc48a4f-1
 - Update to commit dc48a4f73c651a68203769b07ef19c5ac84990ea

* Thu Apr 02 2026 Lachlan Marie <lchlnm@pm.me> - 2603^49.git.c6d2ce0-1
 - Update to commit c6d2ce043f004dd2fcd3c5dfba3cb5e85811f1ce

* Wed Apr 01 2026 Lachlan Marie <lchlnm@pm.me> - 2603^48.git.34b48c4-1
 - Update to commit 34b48c4069087e92644a882437adad75876b9ac5

* Sun Mar 29 2026 Lachlan Marie <lchlnm@pm.me> - 2603^47.git.5b4a596-1
 - Update to commit 5b4a5969cc81c9ef8e7217778baa3c3d81991fe6

* Fri Mar 27 2026 Lachlan Marie <lchlnm@pm.me> - 2603^46.git.b77ddcf-1
 - Update to commit b77ddcf1a78b18a13963299a98ecc06a863beae0

* Fri Mar 27 2026 Lachlan Marie <lchlnm@pm.me> - 2603^45.git.3ef6775-1
 - Update to commit 3ef677537d1573c85dab4b507f805a1e7babe2af

* Thu Mar 26 2026 Lachlan Marie <lchlnm@pm.me> - 2603^44.git.6bd476f-1
 - Update to commit 6bd476fb035db94988e6f09ff16abe016c44ca60

* Wed Mar 25 2026 Lachlan Marie <lchlnm@pm.me> - 2603^43.git.5149ebc-1
 - Update to commit 5149ebc70e95522707d15df9ba55e481c3ddfb7a

* Tue Mar 24 2026 Lachlan Marie <lchlnm@pm.me> - 2603^42.git.6da963a-1
 - Update to commit 6da963a6954eb66531821165a863668acfadff33

* Mon Mar 23 2026 Lachlan Marie <lchlnm@pm.me> - 2603^41.git.bc533c8-1
 - Update to commit bc533c80500ec1bc138ab68db7154d2bbeb2b99d

* Mon Mar 23 2026 Lachlan Marie <lchlnm@pm.me> - 2603^41.git.bc533c8-1
 - Update to commit bc533c80500ec1bc138ab68db7154d2bbeb2b99d

* Mon Mar 16 2026 Lachlan Marie <lchlnm@pm.me> - 2603^40.git.f894cd9-1
 - Update to commit f894cd90f30c8fcd9d881aaa4a7e04c0e58d8537

* Sun Mar 15 2026 Lachlan Marie <lchlnm@pm.me> - 2603^39.git.6177ab9-1
 - Update to commit 6177ab957b60f3d2e71b4c2d4686b71f39d08eb9

* Thu Mar 12 2026 Lachlan Marie <lchlnm@pm.me> - 2603^38.git.957c1fc-1
 - Update to commit 957c1fc4201e0029c091f36604978d610d968e3a

* Wed Mar 11 2026 Lachlan Marie <lchlnm@pm.me> - 2603^37.git.9d4a71b-1
 - Update to commit 9d4a71b57a6b7d0388df58b2615fb73ad93fdea2

* Thu Mar 05 2026 Lachlan Marie <lchlnm@pm.me> - 2603^36.git.9eb639e-1
 - Update to commit 9eb639e89124b5976501029d886740b0e76c01c9

* Sun Mar 01 2026 Lachlan Marie <lchlnm@pm.me> - 2601^35.git.4968dc4-1
 - Update to commit 4968dc4bab80f3a8b296a59df7b9b42ebf40429e

* Sun Jan 25 2026 Lachlan Marie <lchlnm@pm.me> - 2601^34.git.cc54724-1
 - Update to commit cc54724ff18fc77a2315b119888b5691c5f04c0e

* Wed Jan 21 2026 Lachlan Marie <lchlnm@pm.me> - 2601^31.git.cf61d73-1
 - Update to commit cf61d7349a9de3a97eaa9f04b775ace64db801a4

* Wed Jan 21 2026 Lachlan Marie <lchlnm@pm.me> - 2601^30.git.87de3ec-1
 - Update to commit 87de3ec3e3736a685d49dc285abb743b937ef03d

* Mon Jan 19 2026 Lachlan Marie <lchlnm@pm.me> - 2601^29.git.4428dbf-1
 - Update to commit 4428dbf885ebbbba6806f13c3f9c27a672ad3ccf

* Sat Jan 17 2026 Lachlan Marie <lchlnm@pm.me> - 2601^28.git.78fd9b4-1
 - Update to commit 78fd9b4fe47baaf136ae4a551968f8cf6618bfeb

* Wed Jan 14 2026 Lachlan Marie <lchlnm@pm.me> - 2601^27.git.28c486d-1
 - Update to commit 28c486dad5c746607a3c07378aae63601f8a40b8

* Wed Jan 14 2026 Lachlan Marie <lchlnm@pm.me> - 2601^26.git.bcf5345-1
 - Update to commit bcf53458adeb809fa1550713bb0275a336fca22e

* Wed Jan 14 2026 Lachlan Marie <lchlnm@pm.me> - 2601^25.git.6438a83-1
 - Update to commit 6438a838ce875b1e22cc5154b7d610f43ff6bcac

* Tue Jan 13 2026 Lachlan Marie <lchlnm@pm.me> - 2601^24.git.d7d870c-1
 - Update to commit d7d870cb4caee196595ece036113725ee6678758

* Tue Jan 13 2026 Lachlan Marie <lchlnm@pm.me> - 2601^23.git.251a3ba-1
 - Update to commit 251a3babadcfc4a7f0c13f36fa39c720494ad3e5

* Sat Jan 10 2026 Lachlan Marie <lchlnm@pm.me> - 2601^22.git.4c50a92-1
 - Update to commit 4c50a92e1212b6d8be8f75be0a1f17476de470b2

* Thu Jan 08 2026 Lachlan Marie <lchlnm@pm.me> - 2601^21.git.1188c90-1
 - Update to commit 1188c90c10569ca800d7a99c11e59cfeab5e2cc9

* Tue Jan 06 2026 Lachlan Marie <lchlnm@pm.me> - 2512^20.git.651ef64-1
 - Update to commit 651ef64617b8c13d42e8db9433b876cdc0b09759

* Mon Jan 05 2026 Lachlan Marie <lchlnm@pm.me> - 2512^19.git.e1c6a91-1
 - Update to commit e1c6a910d2820cba28d449f0630e6762243b1c2d

* Mon Jan 05 2026 Lachlan Marie <lchlnm@pm.me> - 2512^18.git.b407688-1
 - Update to commit b40768895d0c875a3f131d4ca5008405918ae3c2

* Sat Jan 03 2026 Lachlan Marie <lchlnm@pm.me> - 2512^17.git.62383a1-1
 - Update to commit 62383a1c72940e0d594740a361634d4949eec9e6

* Fri Jan 02 2026 Lachlan Marie <lchlnm@pm.me> - 2512^16.git.a3779be-1
 - Update to commit a3779be9e1c9874386269fb1c8fe5e53d99778f4

* Thu Jan 01 2026 Lachlan Marie <lchlnm@pm.me> - 2512^15.git.4889596-1
 - Update to commit 488959600e27c31c4b009e2f1f89a43d31171f24

* Tue Dec 30 2025 Lachlan Marie <lchlnm@pm.me> - 2512^14.git.c8d72ea-1
 - Update to commit c8d72eabe589392b962bec94d002c5ffdb7381c2

* Tue Dec 30 2025 Lachlan Marie <lchlnm@pm.me> - 2512^13.git.b87bb1d-1
 - Update to commit b87bb1dec615e42d77bbd4e03f58efd86bedbee0

* Mon Dec 29 2025 Lachlan Marie <lchlnm@pm.me> - 2512^12.git.9101e70-1
 - Update to commit 9101e704ce5c343968ba1da57085053a26159770

* Sun Dec 28 2025 Lachlan Marie <lchlnm@pm.me> - 2512^11.git.668e027-1
 - Update to commit 668e0275c39212e7f99af0ef2a64914624b332d8

* Sun Dec 28 2025 Lachlan Marie <lchlnm@pm.me> - 2512^10.git.ce9824a-1
 - Update to commit ce9824a4796a0ff25c022b3d625d37efe6f327f2

* Thu Dec 25 2025 Lachlan Marie <lchlnm@pm.me> - 2512^9.git.b41b967-1
 - Update to commit b41b967ba5892dae6a05dd8acc11bd40f7f3bf58

* Wed Dec 24 2025 Lachlan Marie <lchlnm@pm.me> - 2512^8.git.974ba78-1
 - Update to commit 974ba78a93b80c6258b858c38f23592cf0cc4ee7

* Tue Dec 16 2025 Lachlan Marie <lchlnm@pm.me> - 2512^7.git.d197300-1
 - Update to commit d197300be78c50a8aaacf701922a3d3811c6f0fa

* Tue Dec 16 2025 Lachlan Marie <lchlnm@pm.me> - 2512^6.git.9e8915e-1
 - Update to commit 9e8915ef9ebd7ed8e5b32c39663e4b4d44d06ecb

* Thu Dec 11 2025 Lachlan Marie <lchlnm@pm.me> - 2512^5.git.bf9ab7f-1
 - Update to commit bf9ab7ffbee9bc14f21741fe265d99f4df9a2680

* Wed Dec 10 2025 Lachlan Marie <lchlnm@pm.me> - 2512^4.git.53925dc-1
 - Update to commit 53925dcc3dc0640ac73bcb822811a416a9780f57

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2512^3.git.e859109-1
 - Update to commit e8591090f246c49631c14ef70f32c7df14b5646e

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2512^2.git.2e2563a-1
 - Update to commit 2e2563adc08b5fbf73da22e98cd6498fb567b33b

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2512^1.git.ba1b474-1
 - Update to commit ba1b4744c52c6793cd7506a0bcf66719698fee60

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2512^31.git.ba1b474-1
 - Update to commit ba1b4744c52c6793cd7506a0bcf66719698fee60

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2511^30.git.bd13c02-1
 - Update to commit bd13c024517d738ab1e34b120cc71041f85df618

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2511^29.git.d0e47f9-1
 - Update to commit d0e47f9073744b7cc3d47dbe75513def5ffdd899

* Sat Dec 06 2025 Lachlan Marie <lchlnm@pm.me> - 2511^28.git.c460cf0-1
 - Update to commit c460cf06786315a20aec35fd1286acb7c39e5f51

* Fri Dec 05 2025 Lachlan Marie <lchlnm@pm.me> - 2511^27.git.8bb3398-1
 - Update to commit 8bb33983763c31567b09e650c27a79b99eeaae2e

* Wed Dec 03 2025 Lachlan Marie <lchlnm@pm.me> - 2511^26.git.90c8fcf-1
 - Update to commit 90c8fcf39375fa15c64ebc48f60dd11b8d0d5fa3

* Tue Dec 02 2025 Lachlan Marie <lchlnm@pm.me> - 2511^25.git.e4fa399-1
 - Update to commit e4fa399412dda26ebc07d0371fb6c535da2b1e72

* Tue Dec 02 2025 Lachlan Marie <lchlnm@pm.me> - 2511^24.git.3dd591e-1
 - Update to commit 3dd591e7608f2c2bd5dcf6c144441f1f8675449b

* Sat Nov 29 2025 Lachlan Marie <lchlnm@pm.me> - 2511^23.git.39fb266-1
 - Update to commit 39fb266282dae3cf8c5b18a53ca7424e0458d7b9

* Sat Nov 29 2025 Lachlan Marie <lchlnm@pm.me> - 2511^22.git.3969d0a-1
 - Update to commit 3969d0ac7895241b3340dd0952d2db1d0c8c3684

* Fri Nov 28 2025 Lachlan Marie <lchlnm@pm.me> - 2511^21.git.427b235-1
 - Update to commit 427b235eb5a5edf1f962ab1f520e1896de3619b7

* Fri Nov 28 2025 Lachlan Marie <lchlnm@pm.me> - 2511^20.git.92d5ba5-1
 - Update to commit 92d5ba580fead1610b3e5eb1659d30bae894fe42

* Fri Nov 28 2025 Lachlan Marie <lchlnm@pm.me> - 2511^19.git.57e23b2-1
 - Update to commit 57e23b289a0ae3e1a212bf8ff6b59b5b9c33750c

* Thu Nov 27 2025 Lachlan Marie <lchlnm@pm.me> - 2511^18.git.a27c4b3-1
 - Update to commit a27c4b38606c1c0ca5c7a460c31344a9667ec386

* Tue Nov 25 2025 Lachlan Marie <lchlnm@pm.me> - 2511^17.git.a251e61-1
 - Update to commit a251e618599ec49d45e8a8ff8e4e7e941bfcf89e

* Tue Nov 25 2025 Lachlan Marie <lchlnm@pm.me> - 2511^16.git.6fd471e-1
 - Update to commit 6fd471e652c1b927c7daa32865070446bf883cde

* Mon Nov 24 2025 Lachlan Marie <lchlnm@pm.me> - 2511^15.git.3d69029-1
 - Update to commit 3d69029d335c24bb0548363664d8e3e74e090c03

* Sat Nov 22 2025 Lachlan Marie <lchlnm@pm.me> - 2511^14.git.e2f4065-1
 - Update to commit e2f406537690a0b258fcdde289594dc2be93382d
