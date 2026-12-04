import fs from 'node:fs';
import path from 'node:path';

const [input, output] = process.argv.slice(2);
if (!input || !output) throw new Error('usage: generate-components <catalog.json> <components.md>');
const catalog = JSON.parse(fs.readFileSync(input, 'utf8'));
const guide = catalog.widgetGuide;
if (!guide?.groups?.length || !guide.disambiguations) throw new Error('catalog.json is missing widgetGuide metadata from the kit');

const style = new Set('color fontWeight textAlign italic truncate maxLines tabularNums width weight size fontSize lineHeight minLines strong underline lineThrough inline preserveWhitespace highlight direction align justify wrap gap rowGap columnGap padding background border borderColor radius height minWidth maxWidth minHeight maxHeight flex aspectRatio scrollable clip shadow flush minSize maxSize disableAutoSpacing'.split(' '));

function type(schema) {
  if (!schema) return '?';
  if (schema.$ref) return schema.$ref.split('/').pop();
  if (schema.enum) return schema.enum.join('|');
  if (schema.const !== undefined) return JSON.stringify(schema.const);
  if (schema.anyOf) return [...new Set(schema.anyOf.filter(x => !x.$ref || !/DataBinding|FunctionCall/.test(x.$ref)).map(type))].join('|') || 'value';
  if (Array.isArray(schema.type)) return schema.type.map(t => type({type: t})).join('|');
  if (schema.type === 'string') return 'S';
  if (schema.type === 'number' || schema.type === 'integer') return 'N';
  if (schema.type === 'boolean') return 'B';
  if (schema.type === 'array') {
    const item = type(schema.items);
    return (item.includes('|') && !item.startsWith('{') ? `(${item})` : item) + '[]';
  }
  if (schema.type === 'object') {
    const props = schema.properties || {};
    const names = Object.keys(props);
    if (!names.length) return 'object';
    const required = new Set(schema.required || []);
    return '{' + names.map(key => `${key}${required.has(key) ? '' : '?'}:${type(props[key])}`).join(',') + '}';
  }
  return '?';
}

const grouped = guide.groups.flatMap(group => group.components);
const names = Object.keys(catalog.components);
if (grouped.length !== new Set(grouped).size || names.length !== grouped.length || names.some(name => !grouped.includes(name))) {
  throw new Error('widgetGuide groups must contain every catalog component exactly once');
}

const lines = [
  '# Components', '', `Catalog ID: \`${catalog.catalogId}\``, '',
  'FORMAT: Use an array of A2UI 1.0 operations. Put root first in the flat component list, with unique IDs and child IDs as references. Use {"@path":"/value"} for bindings and {"event":{"name":"action"}} for actions.', '',
  `DESIGN: ${catalog.instructions || 'Use focused layouts, clear labels, and components suited to the data. Provide sources for consequential facts.'}`, '',
  'Signatures use S for string, N for number, B for boolean, and ? for optional props. See catalog.md for exact schemas.', '',
];

for (const group of guide.groups) {
  lines.push(`## ${group.name}: Use for ${group.use}. Prefer ${group.prefer}.`);
  for (const name of group.components) {
    const component = catalog.components[name];
    const required = new Set(component.required || []);
    const props = Object.entries(component.props || {})
      .filter(([key]) => key !== 'component' && (!style.has(key) || required.has(key)))
      .map(([key, schema]) => `${key}${required.has(key) ? '' : '?'}:${type(schema)}`);
    const description = (component.description || `the ${name} component`).split(/(?<=[.!?])\s/)[0].replace(/[.!?]+$/, '');
    const useWhen = `Use when: ${description}.`;
    const disambiguation = guide.disambiguations[name];
    const extra = disambiguation && /[.!?]$/.test(disambiguation) ? disambiguation : `${disambiguation || ''}.`;
    lines.push(`- \`${name}\`(${props.join(', ')}): ${useWhen}${disambiguation ? ` ${extra}` : ''}`);
  }
  lines.push('');
}

fs.mkdirSync(path.dirname(output), {recursive: true});
fs.writeFileSync(output, lines.join('\n').trimEnd() + '\n');
