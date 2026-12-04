#!/bin/sh
set -eu
if [ "$#" -ne 1 ]; then echo 'usage: update-catalog.sh <catalog.json path or release version>' >&2; exit 1; fi
out="$(dirname "$0")/../plugins/visualise/skills/visualise/references/catalog.md"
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
const style = new Set('color fontWeight textAlign italic truncate maxLines tabularNums width weight size fontSize lineHeight minLines strong underline lineThrough inline preserveWhitespace highlight direction align justify wrap gap rowGap columnGap padding background border borderColor radius height minWidth maxWidth minHeight maxHeight flex aspectRatio scrollable clip shadow flush minSize maxSize disableAutoSpacing'.split(' '));
function type(schema) {
 if (!schema) return '?';
 if (schema.$ref) return schema.$ref.split('/').pop();
 if (schema.enum) return schema.enum.join('|');
 if (schema.const) return JSON.stringify(schema.const);
 if (schema.anyOf) return [...new Set(schema.anyOf.filter(x=>!x.$ref || !/DataBinding|FunctionCall/.test(x.$ref)).map(type))].join('|') || 'value';
 if (Array.isArray(schema.type)) return schema.type.map(t=>type({type:t})).join('|');
 if (schema.type==='string') return 'S'; if(schema.type==='number'||schema.type==='integer')return 'N'; if(schema.type==='boolean')return 'B'; if(schema.type==='array'){const item=type(schema.items);return (item.includes('|')&&!item.startsWith('{')?'('+item+')':item)+'[]';}
 if(schema.type==='object') {
  const props=schema.properties||{}; const names=Object.keys(props);
  if (!names.length) return 'object';
  const required=new Set(schema.required||[]);
  return '{'+names.map(key=>`${key}${required.has(key)?'':'?'}:${type(props[key])}`).join(',')+'}';
 }
 return '?';
}
const compact=['# Components', '', `Catalog ID: \`${c.catalogId}\``, '', 'FORMAT: Use an array of A2UI 1.0 operations. Put root first in the flat component list, with unique IDs and child IDs as references. Use {"@path":"/value"} for bindings and {"event":{"name":"action"}} for actions.', '', `DESIGN: ${c.instructions || 'Use focused layouts, clear labels, and components suited to the data. Provide sources for consequential facts.'}`, '', 'Signatures use S for string, N for number, B for boolean, and ? for optional props. See catalog.md for exact schemas.', ''];
for (const [name, component] of Object.entries(c.components)) {
 const required=new Set(component.required||[]);
 const props=Object.entries(component.props||{}).filter(([key])=>key!=='component'&&(!style.has(key)||required.has(key))).map(([key,schema])=>`${key}${required.has(key)?'':'?'}:${type(schema)}`);
 const description=(component.description||'').split(/(?<=[.!?])\s/)[0];
 compact.push(`- \`${name}\`(${props.join(', ')}): ${description}`.trimEnd());
}
fs.writeFileSync(require('path').join(require('path').dirname(process.argv[3]),'components.md'),compact.join('\n')+'\n');
JS
else
  tmp=$(mktemp)
  trap 'rm -f "$tmp"' EXIT
  curl -fsSL "https://github.com/Facets-cloud/visualise-plugin/releases/download/v${1#v}/catalog.json" -o "$tmp"
  "$0" "$tmp"
fi
