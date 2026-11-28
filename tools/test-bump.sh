#!/bin/bash
set -e
a=$(dirname "$(realpath "$0")")
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
printf '#!/bin/sh\ncase "$*" in *wine-staging*) echo "x refs/tags/v$STAGING" ;; *) echo "x refs/tags/wine-$WINE" ;; esac\n' >"$t/git"
chmod +x "$t/git"
cat >"$t/wine.spec" <<'SPEC'
%global wine_staging 1
Name: wine
Version: 11.22
Release: ec5
Summary: s
License: LGPL
%description
d
%changelog
SPEC
run() { WINE=$1 STAGING=$2 MX_RPM_DRY_RUN=0 PATH=$t:$PATH "$a/../wine/wine.update" "$t/wine.spec"; }
[ "$(run 11.23 11.22)" = NOUPDATE ]
grep -qx 'Version: 11.22' "$t/wine.spec"
[ "$(run 11.23 11.23)" = "UPDATE tag 11.23" ]
grep -qx 'Version: 11.23' "$t/wine.spec"
grep -qx 'Release: ec1' "$t/wine.spec"
echo ok
