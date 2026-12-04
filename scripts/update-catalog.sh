#!/bin/sh
set -eu
if [ "$#" -ne 1 ]; then echo 'usage: update-catalog.sh <catalog.json path or release version>' >&2; exit 1; fi
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
out="$script_dir/../plugins/visualise/skills/visualise/references/catalog.md"
if [ -f "$1" ]; then
  node - "$1" "$out" <<'JS'
const fs = require('fs');
const c = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const lines = ['# A2UI component catalog', '', `Catalog ID: \`${c.catalogId}\``, '', 'Generated from catalog.json. Props are JSON Schema; references name shared A2UI types.', ''];
for (const [name, component] of Object.entries(c.components)) {
  lines.push(`## ${name}`, '', component.description || `Use ${name} when this component fits the content.`, '', '**Props**', '');
  for (const [key, schema] of Object.entries(component.props || {})) lines.push(`- \`${key}\`: \`${JSON.stringify(schema).replace(/`/g, "'")}\``);
  lines.push('', `Example component shape: \`{"id":"example","component":"${name}"}\` (add the props needed for your content).`, '');
}
fs.writeFileSync(process.argv[3], lines.join('\n'));
JS
  node "$script_dir/generate-components.mjs" "$1" "$(dirname -- "$out")/components.md"
else
  tmp=$(mktemp)
  trap 'rm -f "$tmp"' EXIT
  curl -fsSL "https://github.com/Facets-cloud/visualise-plugin/releases/download/v${1#v}/catalog.json" -o "$tmp"
  "$0" "$tmp"
fi
