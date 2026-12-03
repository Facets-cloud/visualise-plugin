#!/usr/bin/env python3
import json, pathlib, re, html, sys
from collections import Counter
p=pathlib.Path(sys.argv[1]); output=pathlib.Path(sys.argv[2]); d=json.loads(p.read_text()); source_path=pathlib.Path(d['source'])
if source_path.suffix.lower() != '.md' or output.suffix.lower() != '.html': raise ValueError('expected Markdown source and HTML output')
if output.resolve() in (source_path.resolve(),p.resolve()): raise ValueError('output must differ from inputs')
if source_path.stat().st_size > 1000000 or p.stat().st_size > 250000: raise ValueError('input too large')
raw=source_path.read_text(); sections={}; current=None
for line in raw.splitlines():
 m=re.match(r'^#{1,6} (.*?)(?:\s+#+)?$',line)
 if m:
  current=m.group(1)
  if current in sections: raise ValueError('duplicate heading: '+current)
  sections[current]=[]
 if current: sections[current].append(line)
if d.get('version') != 1 or not isinstance(d.get('blocks'),list) or not d['blocks']: raise ValueError('invalid envelope')
number=re.compile(r'-?\d+(?:[.,]\d+)*%?')
def table_rows(text):
 lines=text.splitlines(); tables=[]; i=0
 while i+1<len(lines):
  if '|' in lines[i] and re.match(r'^\s*\|?\s*:?-{3,}',lines[i+1]):
   def cells(line): return [x.strip() for x in line.strip().strip('|').split('|')]
   cols=cells(lines[i]); rows=[]; i+=2
   while i<len(lines) and '|' in lines[i] and lines[i].strip(): rows.append(cells(lines[i])); i+=1
   tables.append((cols,rows))
  else: i+=1
 return tables
def numeric_text(x):
 if isinstance(x,dict): return ' '.join(numeric_text(v) for k,v in x.items() if k not in ('total_rows','filter_column','sections','section','type','sortable','searchable'))
 if isinstance(x,list): return ' '.join(map(numeric_text,x))
 return str(x) if not isinstance(x,bool) else ''
for text in [d['title'], d['omissions']] + [t['label'] for t in d.get('tabs',[])]:
 for n in number.findall(text):
  if n not in set(number.findall(raw)): raise ValueError('number not in source: '+n)
for b in d['blocks']:
 if b['section'] not in sections: raise ValueError('unknown section '+b['section'])
 refs=[b['section']]+b.get('sections',[])
 if any(s not in sections for s in refs): raise ValueError('unknown section')
 source='\n'.join('\n'.join(sections[s]) for s in refs)
 source_numbers=set(number.findall(source))
 for n in number.findall(numeric_text(b)):
  if n not in source_numbers: raise ValueError('number not in source section: '+n)
 if b['type'] in ('quote','diagram') and b['text'] not in source: raise ValueError('quote or diagram not in section')
 if b['type']=='table':
  matches=[rows for cols,rows in table_rows(source) if cols==b['columns'] and not (Counter(map(tuple,b['rows'])) - Counter(map(tuple,rows))) and len(rows)==b['total_rows']]
  if not matches: raise ValueError('table rows or total do not match source table')
 if b['type']=='matrix':
  if not any(cols[1:]==b['columns'] and all([r['label']]+r['cells'] in rows for r in b['rows']) for cols,rows in table_rows(source)): raise ValueError('matrix does not match source table')
if not d.get('tabs'): d['tabs']=[{'label':'Overview','blocks':list(range(len(d['blocks'])))}]
indices=[i for t in d['tabs'] for i in t['blocks']]
if sorted(indices)!=list(range(len(d['blocks']))): raise ValueError('tabs must contain each block once')
e=lambda x:html.escape(str(x),quote=True); ids={s:'source-'+str(i) for i,s in enumerate(sections)}
def block(b):
 t=b['type'];c=''
 if t=='status': c='<strong class="state">'+e(b['state'])+'</strong><p>'+e(b['detail'])+'</p>'
 elif t=='kpi': c='<strong class="state">'+e(b['value'])+'</strong><p>'+e(b['context'])+'</p>'
 elif t=='callout':c='<span class="badge">'+e(b['kind'])+'</span><p>'+e(b['text'])+'</p>'
 elif t=='quote':c='<blockquote>'+e(b['text'])+'</blockquote>'
 elif t=='chart':
  peak=max(x['value'] for x in b['series']) or 1
  c='<p class="muted">'+e(b['unit'])+' · focus or hover bars for detail</p>'+''.join('<div class="barrow"><span>'+e(x['label'])+'</span><span class="bar-hit" tabindex="0" role="img" aria-label="'+e(x.get('detail',x['label']))+'" title="'+e(x.get('detail',x['label']))+'"><span class="tip">'+e(x.get('detail',x['label']))+'</span><i style="width:'+str(round(x['value']/peak*100))+'%"></i></span><b>'+e(x['value'])+'</b></div>' for x in b['series'])
 elif t=='table':
  opts=sorted(set(row[b['filter_column']] for row in b['rows'])) if 'filter_column' in b else []
  c='<p>'+str(len(b['rows']))+' included · '+str(b['total_rows'])+' source rows</p><div class="tools"><label>Search included rows <input data-search type="search"></label><label>Filter '+e(b['columns'][b.get('filter_column',0)])+' <select data-filter><option value="">All</option>'+''.join('<option>'+e(x)+'</option>' for x in opts)+'</select></label></div><p class="muted" data-count></p><div class="scroll"><table data-table data-total="'+str(b['total_rows'])+'" data-filter-col="'+str(b.get('filter_column',0))+'"><thead><tr>'+''.join('<th scope="col"><button data-sort="'+str(i)+'">'+e(x)+' ↕</button></th>' for i,x in enumerate(b['columns']))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+e(x)+'</td>' for x in row)+'</tr>' for row in b['rows'])+'</tbody></table></div>'
 elif t=='timeline':c='<ol>'+''.join('<li><b>'+e(x['label'])+'</b> '+e(x['detail'])+'</li>' for x in b['items'])+'</ol>'
 elif t=='gauge':c='<strong class="state">'+e(b['value'])+' / '+e(b['total'])+'</strong><p>'+e(b['context'])+'</p><meter min="0" max="'+e(b['total'])+'" value="'+e(b['value'])+'">'+e(b['value'])+' of '+e(b['total'])+'</meter>'
 elif t=='diagram':c='<pre>'+e(b['text'])+'</pre>'
 elif t=='comparison':c='<p><b>'+e(b['left']['label'])+'</b> '+e(b['left']['value'])+' · <b>'+e(b['right']['label'])+'</b> '+e(b['right']['value'])+'</p><p>'+e(b['context'])+'</p>'
 elif t in ('key_values','badges'):c='<dl>'+''.join('<dt>'+e(x.get('key',x.get('label','')))+'</dt><dd>'+e(x['value'])+'</dd>' for x in b['items'])+'</dl>'
 elif t=='checklist':c='<ul>'+''.join('<li>'+e(x['text'])+' — '+e(x['status'])+'</li>' for x in b['items'])+'</ul>'
 elif t=='collapse':c='<details><summary>'+e(b['summary'])+'</summary><p>'+e(b['text'])+'</p></details>'
 elif t=='matrix':c='<p class="muted">'+e(b['legend'])+'</p><div class="scroll"><table><thead><tr><th>Resource</th>'+''.join('<th>'+e(x)+'</th>' for x in b['columns'])+'</tr></thead><tbody>'+''.join('<tr><th>'+e(r['label'])+'</th>'+''.join('<td><span class="cell '+('on' if x=='ON' else '')+'">'+e(x)+'</span></td>' for x in r['cells'])+'</tr>' for r in b['rows'])+'</tbody></table></div>'
 else: raise ValueError(t)
 detail=b.get('detail','') if t not in ('status',) else ''
 if detail:c+='<details class="card-detail"><summary>More detail</summary><p>'+e(detail)+'</p></details>'
 links=list(dict.fromkeys([b['section']]+b.get('sections',[])))
 wide=' tile-wide' if t in ('table','chart','matrix','diagram') else ''
 if len(links)==1:
  source_links='<a class="source-icon" href="#'+ids[links[0]]+'" aria-label="Source: '+e(links[0])+'" title="Source: '+e(links[0])+'">↗</a>'
 else:
  entries=''.join('<a class="source-icon source-entry" href="#'+ids[s]+'" aria-label="Source: '+e(s)+'">'+e(s)+'</a>' for s in links)
  source_links='<details class="source-menu"><summary>↗ '+str(len(links))+' sources</summary><div class="source-popover">'+entries+'</div></details>'
 return '<article class="tile tile-'+e(t)+wide+'"><div class="tile-head"><div class="eyebrow">'+e(t)+'</div><div class="source-links">'+source_links+'</div></div><h2>'+e(b['title'])+'</h2>'+c+'</article>'
panels='';tabs=''
for i,tab in enumerate(d['tabs']):
 tabs+='<button role="tab" id="tab-'+str(i)+'" aria-selected="'+('true' if i==0 else 'false')+'" aria-controls="panel-'+str(i)+'" tabindex="'+('0' if i==0 else '-1')+'">'+e(tab['label'])+'</button>'
 metrics=[j for j in tab['blocks'] if d['blocks'][j]['type'] in ('kpi','status','gauge')]
 remaining=[j for j in tab['blocks'] if j not in metrics]
 panels+='<div role="tabpanel" id="panel-'+str(i)+'" aria-labelledby="tab-'+str(i)+'" '+('' if i==0 else 'hidden')+'><div class="metric-strip">'+''.join(block(d['blocks'][j]) for j in metrics)+'</div><div class="dashboard-grid">'+''.join(block(d['blocks'][j]) for j in remaining)+'</div></div>'
used=list(dict.fromkeys(s for b in d['blocks'] for s in [b['section']]+b.get('sections',[])))
sources=''.join('<section id="'+ids[s]+'"><h3>'+e(s)+'</h3><pre>'+e('\n'.join(sections[s]))+'</pre></section>' for s in used)
style='''<style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#05080d;color:#d6ebf7;font:13px/1.45 system-ui,sans-serif}main{max-width:1600px;margin:auto;padding:18px 22px}header{border-bottom:1px solid #14324a;padding:0 0 10px}h1{font-size:clamp(1.3rem,2vw,1.8rem);line-height:1.15;margin:3px 0}h2{font-size:14px;line-height:1.25;margin:2px 0 7px;color:#eaf8ff}.eyebrow{color:#4fd8ff;font-size:10px;letter-spacing:.09em;text-transform:uppercase}.muted{color:#afc1cd}p{margin:4px 0}.metric-strip{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:8px;margin-bottom:8px}.metric-strip:empty{display:none}.dashboard-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;align-items:start}.tile{background:#0a111b;border:1px solid #1d4d6e;border-radius:5px;padding:10px 12px;min-width:0}.tile-wide{grid-column:span 2}.tile-head{display:flex;justify-content:space-between;align-items:center;gap:6px}.source-links{display:flex;gap:4px}.source-menu{position:relative}.source-menu summary{font-size:12px;list-style:none;border:1px solid #1d4d6e;border-radius:3px;padding:0 5px;line-height:18px;white-space:nowrap}.source-menu summary::-webkit-details-marker{display:none}.source-popover{position:absolute;right:0;top:100%;z-index:5;background:#0a111b;border:1px solid #1d4d6e;border-radius:4px;padding:4px;width:max-content;max-width:min(70vw,320px);max-height:240px;overflow:auto;box-shadow:0 8px 20px #0009}.source-popover .source-entry{display:block;white-space:normal;overflow-wrap:anywhere;border:0;padding:5px}.source-icon{font-size:12px;text-decoration:none;border:1px solid #1d4d6e;border-radius:3px;padding:0 5px;line-height:18px}.source-icon:hover{background:#14324a}a{color:#9ae9ff}.state{font-size:1.25rem;line-height:1.15;color:#ffb547}.badge{color:#ffb547;font-size:11px;text-transform:uppercase}blockquote{margin:0;border-left:2px solid #ffb547;padding-left:9px}ol,ul{padding-left:1.3em;margin:4px 0}li{margin:3px 0}.barrow{display:grid;grid-template-columns:minmax(85px,1fr) 2fr 50px;align-items:center;gap:8px;margin:3px 0}.bar-hit{display:block;width:100%;padding:6px 0;position:relative}.tip{display:none;position:absolute;z-index:2;bottom:100%;left:0;background:#25475b;color:#fff;padding:6px 9px;border-radius:4px;white-space:normal;min-width:190px}.bar-hit:hover .tip,.bar-hit:focus .tip{display:block}.barrow i{display:block;height:8px;background:#4fd8ff;border-radius:4px}.scroll{overflow:auto}table{border-collapse:collapse;font-size:12px;width:100%}td,th{padding:5px 7px;border-bottom:1px solid #1d4d6e;text-align:left;vertical-align:top}td{min-width:60px}th{color:#9ae9ff}table button{white-space:nowrap}.tools{display:flex;flex-wrap:wrap;gap:7px}.tools label{font-size:11px;color:#b9ced8}input,select,button{background:#0a111b;color:#d6ebf7;border:1px solid #1d4d6e;border-radius:4px;padding:4px 7px;font:inherit}input{max-width:160px}button{cursor:pointer}button:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible,.bar-hit:focus-visible,a:focus-visible{outline:2px solid #4fd8ff;outline-offset:2px}.tabs{display:flex;flex-wrap:wrap;gap:5px;margin:10px 0}.tabs [aria-selected=true]{background:#14324a;border-color:#4fd8ff}.cell{display:inline-block;border-radius:3px;padding:1px 4px;background:#22323d}.cell.on{background:#17524d;color:#a4f1de}meter{width:100%}details.card-detail{margin-top:7px}details.sources{margin-top:18px}details section{padding:10px 0;border-bottom:1px solid #14324a}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:12px/1.4 ui-monospace,monospace}summary{cursor:pointer;color:#9ae9ff}[hidden]{display:none!important}@media(max-width:900px){.dashboard-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){main{padding:12px}.dashboard-grid{grid-template-columns:1fr}.tile-wide{grid-column:auto}}
</style>'''
script='''<script>document.querySelectorAll('.source-icon').forEach(a=>a.addEventListener('click',()=>{const target=document.getElementById(a.hash.slice(1));if(target){const details=target.closest('details');if(details)details.open=true}}));document.querySelectorAll('[role=tab]').forEach((tab,idx,all)=>{function select(t){all.forEach(x=>{let on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on})}tab.addEventListener('click',()=>select(tab));tab.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();let t=all[(idx+(e.key==='ArrowRight'?1:all.length-1))%all.length];select(t);t.focus()}})});document.querySelectorAll('[data-table]').forEach(table=>{const card=table.closest('article'),input=card.querySelector('[data-search]'),filter=card.querySelector('[data-filter]'),count=card.querySelector('[data-count]'),rows=[...table.tBodies[0].rows],col=Number(table.dataset.filterCol);let sortCol=-1,dir=1;function update(){let n=0;rows.forEach(r=>{let show=r.textContent.toLowerCase().includes(input.value.toLowerCase())&&(!filter.value||r.cells[col].textContent===filter.value);r.hidden=!show;if(show)n++});count.textContent=n+' matching of '+rows.length+' included · '+table.dataset.total+' source rows'}input.addEventListener('input',update);filter.addEventListener('change',update);table.querySelectorAll('[data-sort]').forEach(b=>b.addEventListener('click',()=>{let c=Number(b.dataset.sort);dir=sortCol===c?-dir:1;sortCol=c;rows.sort((a,z)=>dir*a.cells[c].textContent.localeCompare(z.cells[c].textContent,undefined,{numeric:true}));rows.forEach(r=>table.tBodies[0].append(r));update()}));update()});</script>'''
out='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+e(d['title'])+'</title>'+style+'<main><header><div class="eyebrow">Document overview · local mockup</div><h1>'+e(d['title'])+'</h1><p class="muted">'+e(d['omissions'])+'</p><a href="'+pathlib.Path(d['source']).as_uri()+'">Open original Markdown ↗</a></header><div class="tabs" role="tablist" aria-label="Overview sections">'+tabs+'</div>'+panels+'<details class="sources"><summary>Referenced source sections</summary>'+sources+'</details></main>'+script+'</html>'
pathlib.Path(sys.argv[2]).write_text(out)
print(p.name,'rendered',len(d['blocks']),'blocks')
