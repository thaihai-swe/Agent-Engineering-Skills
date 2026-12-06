"""Offline graph renderer: layered Graphviz SVG/PNG, self-contained searchable HTML."""
import argparse, html, json, re, subprocess, shutil
from pathlib import Path

def validate(graph):
    if not isinstance(graph,dict): raise ValueError('Graph must be an object')
    nodes=graph.get('nodes'); edges=graph.get('edges')
    if not isinstance(nodes,list) or not nodes or len(nodes)>200 or not isinstance(edges,list) or len(edges)>1000: raise ValueError('Expected 1–200 nodes and at most 1000 edges')
    ids=set()
    for n in nodes:
        if not isinstance(n,dict) or not isinstance(n.get('id'),str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',n['id']) or n['id'] in ids: raise ValueError('Invalid or duplicate node ID')
        ids.add(n['id'])
    for n in nodes:
        if not isinstance(n.get('label'),str) or not n['label'].strip(): raise ValueError('Missing node label')
        for key in ('label','evidence','group'):
            if key in n and (not isinstance(n[key],str) or len(n[key])>2000): raise ValueError('Invalid node field')
    for e in edges:
        if not isinstance(e,dict) or not isinstance(e.get('source'),str) or not isinstance(e.get('target'),str) or e['source'] not in ids or e['target'] not in ids: raise ValueError('Unresolved edge')
        for key in ('label','evidence'):
            if key in e and (not isinstance(e[key],str) or len(e[key])>2000): raise ValueError('Invalid edge field')
    return nodes,edges

def dot_source(graph):
    nodes,edges=validate(graph)
    # Only fixed DOT attributes are accepted. Escape user strings as quoted labels.
    def q(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\r',' ').replace('\n','\\n').replace('\x00','')+'"'
    ids={n['id']:f'n{i}' for i,n in enumerate(nodes)}
    parts=['digraph architecture {','graph [rankdir=LR, bgcolor="white", pad=0.25, nodesep=0.5, ranksep=0.8];','node [shape=box, style="rounded,filled", fillcolor="#eaf1f8", color="#64748b", fontname="Helvetica"];','edge [color="#475569", fontname="Helvetica", fontsize=10];']
    groups={}
    for n in nodes: groups.setdefault(n.get('group',''),[]).append(n)
    for i,(g,ns) in enumerate(groups.items()):
        if g: parts.append(f'subgraph cluster_{i} {{ label={q(g)}; color="#94a3b8";')
        for n in ns: parts.append(f'{ids[n["id"]]} [label={q(n["label"])}];')
        if g: parts.append('}')
    for e in edges: parts.append(f'{ids[e["source"]]} -> {ids[e["target"]]} [label={q(e.get("label",""))}];')
    return '\n'.join(parts+['}'])

def graphic(graph,fmt):
    if fmt not in ('svg','png'): raise ValueError('Unsupported format')
    if not shutil.which('dot'): raise RuntimeError('Graphviz dot unavailable; install separately with permission')
    p=subprocess.run(['dot','-T'+fmt],input=dot_source(graph).encode(),capture_output=True,timeout=30,check=True)
    return p.stdout

def render(graph):
    nodes,edges=validate(graph); esc=lambda s:html.escape(str(s),quote=True)
    svg=graphic(graph,'svg').decode(); svg=svg[svg.index('<svg'):]
    details=''.join(f'<li>{esc(n["label"])} — {esc(n.get("evidence","Unverified"))}</li>' for n in nodes)
    relationships=''.join(f'<li>{esc(e["source"])} → {esc(e["target"])}: {esc(e.get("label","Unspecified"))} — {esc(e.get("evidence","Unverified"))}</li>' for e in edges)
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Architecture map</title><style>body{{font:16px system-ui;margin:2rem;color:#172033;background:white}}body.dark{{color:#eee;background:#172033}}.graph{{overflow:auto;background:white;border:1px solid #94a3b8}}svg{{max-width:100%;height:auto}}li{{margin:.5rem}}input,button{{font:inherit;margin:.25rem}}</style><h1>Architecture map</h1><button onclick="document.body.classList.toggle('dark')">Toggle theme</button><div class="graph">{svg}</div><label>Filter evidence <input id="filter" type="search"></label><details open><summary>Node evidence</summary><ul>{details}</ul></details><details open><summary>Relationships</summary><ul>{relationships}</ul></details><script>document.getElementById('filter').addEventListener('input',function(){{let q=this.value.toLowerCase();document.querySelectorAll('li').forEach(x=>x.hidden=!x.textContent.toLowerCase().includes(q));}});</script></html>'''

def main():
    p=argparse.ArgumentParser();p.add_argument('graph',type=Path);p.add_argument('output',type=Path);a=p.parse_args();g=json.loads(a.graph.read_text());fmt=a.output.suffix.lower()[1:]
    if fmt not in ('html','svg','png','dot'):p.error('Output must be .html, .svg, .png or .dot')
    content=render(g).encode() if fmt=='html' else dot_source(g).encode() if fmt=='dot' else graphic(g,fmt)
    with a.output.open('xb') as f:f.write(content)
if __name__=='__main__':main()
