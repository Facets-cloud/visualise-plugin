#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/plugin/bin" "$tmp/plugin/.claude-plugin" "$tmp/home" "$tmp/releases"
cp "$root/plugins/visualise/bin/a2ui" "$tmp/plugin/bin/a2ui"
cp "$root/plugins/visualise/.claude-plugin/plugin.json" "$tmp/plugin/.claude-plugin/plugin.json"
printf '#!/bin/sh\nprintf "called:%%s\\n" "$*"\n' > "$tmp/fake"
chmod +x "$tmp/fake"
[ "$(A2UI_BIN="$tmp/fake" "$tmp/plugin/bin/a2ui" push file)" = 'called:push file' ]
printf '#!/bin/sh\nprintf "%%s\n" "${A2UI_PLUGIN_VERSION:-missing}"\n' > "$tmp/version-probe"
chmod +x "$tmp/version-probe"
expected_version=$(sed -n 's/.*"version"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' "$tmp/plugin/.claude-plugin/plugin.json" | head -n 1)
[ "$(A2UI_BIN="$tmp/version-probe" "$tmp/plugin/bin/a2ui" status)" = "$expected_version" ]
os=$(uname -s | tr '[:upper:]' '[:lower:]'); arch=$(uname -m); case "$arch" in x86_64) arch=amd64;; arm64|aarch64) arch=arm64;; esac
cp "$tmp/fake" "$tmp/plugin/bin/a2ui-$os-$arch"
[ "$(A2UI_HOME="$tmp/home" "$tmp/plugin/bin/a2ui" status)" = 'called:status' ]
rm "$tmp/plugin/bin/a2ui-$os-$arch"
cp "$tmp/fake" "$tmp/releases/a2ui-$os-$arch"
printf '0000000000000000000000000000000000000000000000000000000000000000  a2ui-%s-%s\n' "$os" "$arch" > "$tmp/releases/checksums.txt"
set +e
A2UI_HOME="$tmp/home" A2UI_RELEASE_BASE="file://$tmp/releases" "$tmp/plugin/bin/a2ui" status >/dev/null 2>&1
status=$?
set -e
[ "$status" -eq 3 ]
if command -v sha256sum >/dev/null 2>&1; then sha256sum "$tmp/releases/a2ui-$os-$arch" | awk -v n="a2ui-$os-$arch" '{print $1 "  " n}' > "$tmp/releases/checksums.txt"; else shasum -a 256 "$tmp/releases/a2ui-$os-$arch" | awk -v n="a2ui-$os-$arch" '{print $1 "  " n}' > "$tmp/releases/checksums.txt"; fi
[ "$(A2UI_HOME="$tmp/home" A2UI_RELEASE_BASE="file://$tmp/releases" "$tmp/plugin/bin/a2ui" status)" = 'called:status' ]
[ -z "$(find "$tmp/home/bin" -name '.download.*' -print)" ]
echo 'launcher tests passed'
