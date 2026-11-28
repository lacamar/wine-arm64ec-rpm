# wine-aarch64-rpm
RPM specs for Wine and FEXEmu Wine DLLs with experimental ARM64EC support.

This will let you run Windows 32bit and 64bit software on an aarch64 16k Linux host (e.g. Asahi Linux).

Using Wine in this configuration is very prone to bugs, so you should expect most software to not run. This is an area of the Wine and FEX projects that is being actively developed, so support is improving.

Wine is built from mainline wine sources and wine-staging patches with patches from the bylaws [upstream-arm64ec branch](https://github.com/bylaws/wine/tree/upstream-arm64ec).

For building FEXEmu Wine DLLs, it uses this LLVM-Mingw toolchain provided by the [bylaws' branch](https://github.com/bylaws/llvm-mingw).

The RPMs built from these specs are available on my [Copr repo](https://copr.fedorainfracloud.org/coprs/lacamar/wine-arm64ec/).

Add the Copr repo and install the packages it provides to use Wine without having to build them.

```
sudo dnf copr enable lacamar/wine-arm64ec
sudo dnf install fex-emu-wine wine            # latest releases
sudo dnf install fex-emu-wine-git wine-git   # or follow upstream HEAD
```

To rebuild the packages locally, use `mock`:

```
dnf download --source fex-emu-wine wine
mock -r fedora-44-aarch64 -a https://download.copr.fedorainfracloud.org/results/lacamar/wine-arm64ec/fedora-44-aarch64/ --rebuild fex-emu-wine-*.src.rpm wine-*.src.rpm
```

## Fedora packages

Fedora does not ship ARM64EC Wine yet. Use the Copr repo until Fedora accepts the items below.

| Package | Status |
| --- | --- |
| `wine` | [rpms/wine PR #27](https://src.fedoraproject.org/rpms/wine/pull-request/27) is open. It adds aarch64 builds with ARM64EC, rebased on 11.21 without the bylaws patches. Its diff shows the `wine.spec` changes. |
| bylaws and local Wine patches | Not in the Fedora PR. The PR reviewer [agrees to apply the bylaws patches](https://src.fedoraproject.org/rpms/wine/pull-request/27#comment-297261) when they are at least in open upstream Wine merge requests. |
| `mingw-wine-gecko`, `wine-mono` | [rpms/mingw-wine-gecko PR #3](https://src.fedoraproject.org/rpms/mingw-wine-gecko/pull-request/3) and [rpms/wine-mono PR #5](https://src.fedoraproject.org/rpms/wine-mono/pull-request/5) are open. They add aarch64 builds. |
| `libwow64fex.dll`, `libarm64ecfex.dll` | Fedora's `fex-emu` does not build them. `fex-emu-wine` uses the prebuilt bylaws llvm-mingw, which Fedora does not allow. Fedora has no ARM64 mingw toolchain package. |

## Arch Linux ARM

PKGBUILDs in `arch/`. Prebuilt packages (aarch64) are in the `arch-repo` release. Add to `/etc/pacman.conf`:

```
[wine-arm64ec]
SigLevel = Optional TrustAll
Server = https://github.com/lacamar/wine-arm64ec-rpm/releases/download/arch-repo
```

```
sudo pacman -Syu wine-git wine-dxvk-git wine-vkd3d-proton-git
```

`wine-git` pulls in `fex-emu-wine-git` (the x86/x64 emulator DLLs); it replaces AUR `wine-asahi-git` and `fex-emu-wine-git`. A self-built Wine that fails with `failed to load L"\\??\\C:\\windows\\syswow64\\ntdll.dll" error c0000135` was built without the i386 PE target (`--enable-archs=arm64ec,aarch64,i386 --with-mingw=clang`) or lacks FEX's `libwow64fex.dll`/`libarm64ecfex.dll`.

To build and install from source, run `arch/build.sh` in a clone of this repo. It builds all packages in dependency order; give package names to build only those (`arch/build.sh wine-git`). The -git PKGBUILDs read commit, refs and patch lists from the RPM specs, so they follow spec bumps; checksums are skipped.

Maintainers: `arch/publish.sh` rebuilds stale packages and updates the release. `arch/test-build.sh` checks `arch/build.sh` with a stub `makepkg`.

## x64 programs and ARM64EC mode

Wine picks the mode from the executable: 32-bit x86 programs run in wow64 mode, 64-bit x86-64 programs in ARM64EC mode. No setting changes this; wow64 cannot run x86-64 code. Wine 10.20 and older print `starting ... in experimental ARM64EC mode` for every x64 program; this line is not an error.

`virtual_setup_exception stack overflow` means a thread used up its stack, usually through a Wine or FEX bug. Update first (`sudo dnf upgrade` or `sudo pacman -Syu`). If the overflow also stopped the Wine Mono install (`MsiInstallProduct failed, err=1627`), run `wineboot -u` in the prefix after the update. If the program still crashes on Fedora, try the other FEX build (`sudo dnf swap fex-emu-wine fex-emu-wine-git`, or back). Then open an issue with the installed Wine and FEX versions and the terminal output.

`System.OutOfMemoryException` in a .NET program with a small GC heap (OpenRA and OpenHV in `Sheet.CreateBuffer`): update first. If it stays, set `DOTNET_GCgen0size=0x4000000` (64 MB gen0 budget) in the program's environment.

## Slow or freezing prefixes

Wine before 11.21-ec4 / wine-git ec.33 stored every Bluetooth device BlueZ scanned in `system.reg`, which can reach gigabytes and stall wineserver. With the prefix's programs closed, run `tools/prune-winebth ~/path/to/prefix`.

## Development

Each package has `<name>.spec` (latest release) and `<name>-git.spec` (upstream HEAD).

```
just lint          # rpmlint staged specs
just test          # precheck specs changed since upstream
tools/bump SPEC    # move a spec to upstream's latest release / HEAD
just ci [SPEC]     # bump, build, A/B-test against the shipped build (report only)
just ci-timer      # daily CI run via a systemd user timer
```

The CI runs on an Asahi machine (aarch64, 16K pages): Wine's winetest modules, FEX's ASM suites
through the shipped FEX DLLs, vkd3d-proton's d3d12 suite and `ci/tests/hostpage.c` (4K guest pages
on 16K host pages), comparing each candidate with the build currently on COPR.
