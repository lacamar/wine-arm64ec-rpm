#!/bin/bash
set -e
r=$(realpath "$(dirname "$0")/..")
a=$r/arch
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
printf '#!/bin/sh\npwd >>"%s"\n' "$t/log" >"$t/makepkg"
chmod +x "$t/makepkg"
run() { : >"$t/log"; (cd "$t" && PATH=$t:$PATH "$a/build.sh" "$@"); }
expect() { for p; do echo "$a/$p"; done | diff - "$t/log"; }
run
expect fex-emu-wine-git wine-mono wine-gecko wine-git wine-dxvk-git wine-vkd3d-proton-git wine-d7vk-git
run wine-gecko
expect wine-gecko

fail() { echo "$_spec: $*"; exit 1; }
for b in "$a"/*/PKGBUILD; do
  s=$(sed -n 's|^_spec=\$startdir/\.\./\.\./||p' "$b")
  [ -n "$s" ] || continue
  (
    _spec=$r/$s
    [ -f "$_spec" ] || fail missing
    . "$a/spec.sh"
    [[ $pkgver =~ ^[0-9][0-9.]*\.r[0-9]+\.g[0-9a-f]{7}$ ]] || fail "pkgver $pkgver"
    [[ $pkgrel =~ ^[0-9]+$ ]] || fail "pkgrel $pkgrel"
    e=$(_extsrc)
    if grep -q _extsrc "$b"; then [ -n "$e" ] || fail "no external sources"; fi
    for x in $e; do
      [[ $x =~ ^[^/]+-[0-9a-f]+\.tar\.gz::https://github\.com/[^/]+/[^/]+/archive/[0-9a-f]+\.tar\.gz$ ]] || fail "source $x"
    done
  )
done
"$r/tools/test-d7vk-update.sh"
echo ok
