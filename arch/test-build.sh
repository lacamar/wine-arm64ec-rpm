#!/bin/bash
set -e
a=$(dirname "$(realpath "$0")")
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
echo ok
