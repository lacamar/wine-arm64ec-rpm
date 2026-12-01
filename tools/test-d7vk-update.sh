#!/bin/bash
set -e
a=$(dirname "$(realpath "$0")")
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
printf '#!/bin/sh\nfor v in $TAGS; do echo "x refs/tags/v$v"; done\n' >"$t/git"
printf '#!/bin/sh\n' >"$t/gh"
printf '#!/bin/sh\necho "T <t@t>"\n' >"$t/rpmdev-packager"
chmod +x "$t/git" "$t/gh" "$t/rpmdev-packager"
cat >"$t/sitecustomize.py" <<'PY'
import io, json, os, urllib.request
class Reply(io.BytesIO):
    headers = type("Headers", (), {"get_content_type": lambda self: "application/json"})()
releases = [{"tag_name": f"v{v}", "prerelease": False} for v in os.environ["RELEASES"].split()]
urllib.request.urlopen = lambda req, timeout=None: Reply(json.dumps(releases).encode())
PY
cat >"$t/wine-d7vk.spec" <<'SPEC'
Name: wine-d7vk
Epoch: 1
Version: 2.4
Release: ec2
Summary: s
License: zlib
%description
d
%changelog
SPEC
run() { TAGS=$1 RELEASES=$2 PYTHONPATH=$t MX_RPM_DRY_RUN=0 PATH=$t:$PATH "$a/../wine-d7vk/wine-d7vk.update" "$t/wine-d7vk.spec"; }
[ "$(run '2.4 3.2' 2.4)" = NOUPDATE ]
grep -qx 'Version: 2.4' "$t/wine-d7vk.spec"
[ "$(run '2.4 2.5 3.2' '2.4 2.5')" = "UPDATE tag 2.5" ]
grep -qx 'Version: 2.5' "$t/wine-d7vk.spec"
grep -qx 'Release: ec1' "$t/wine-d7vk.spec"
echo ok
