#!/bin/bash
set -e
a=$(dirname "$(realpath "$0")")
[ $# -gt 0 ] || set -- fex-emu-wine-git wine-mono wine-gecko wine-git wine-dxvk-git wine-vkd3d-proton-git wine-d7vk-git
for d; do
  cd "$a/$d"
  makepkg -Csfi --noconfirm --needed
done
