from pathlib import Path
import re, sys, json
import yaml
ROOT=Path(__file__).resolve().parents[1]
class UniqueLoader(yaml.SafeLoader): pass
def mapping(loader,node):
    out={}
    for k,v in node.value:
        key=loader.construct_object(k)
        if key in out: raise ValueError(f'duplicate YAML key: {key}')
        out[key]=loader.construct_object(v)
    return out
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,mapping)
def validate(root):
    errors=[]; dirs=sorted((root/'skills').iterdir())
    for d in dirs:
        if not d.is_dir(): continue
        try:
            if d.is_symlink() or any(p.is_symlink() for p in d.rglob('*')): raise ValueError('symlink')
            s=(d/'SKILL.md').read_text(); m=re.match(r'\A---\n(.*?)\n---\n(.*)\Z',s,re.S)
            if not m: raise ValueError('invalid frontmatter')
            meta=yaml.load(m[1],Loader=UniqueLoader)
            if not isinstance(meta,dict) or set(meta)-{'name','description','license','compatibility','metadata','allowed-tools'}: raise ValueError('invalid metadata keys')
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',d.name) or len(d.name)>64 or meta.get('name')!=d.name: raise ValueError('invalid name')
            desc=meta.get('description');
            if not isinstance(desc,str) or not 1<=len(desc.strip())<=1024: raise ValueError('invalid description')
            if 'metadata' in meta and (not isinstance(meta['metadata'],dict) or any(not isinstance(k,str) or not isinstance(v,str) for k,v in meta['metadata'].items())): raise ValueError('metadata must contain string pairs')
            if 'compatibility' in meta and (not isinstance(meta['compatibility'],str) or not 1<=len(meta['compatibility'])<=500): raise ValueError('invalid compatibility')
            for target in re.findall(r'\]\(([^)]+)\)',m[2]):
                if '://' in target or target.startswith('#'): continue
                t=(d/target.split('#')[0]).resolve()
                if not t.is_relative_to(d.resolve()) or not t.exists(): raise ValueError(f'unresolved local link {target}')
            cases=json.loads((d/'evaluations/cases.json').read_text()); ids=set()
            if not isinstance(cases,list) or not cases: raise ValueError('missing cases')
            for c in cases:
                if not all(isinstance(c.get(k),str) and c[k].strip() for k in ('id','input','expected')) or c['id'] in ids: raise ValueError('invalid evaluation case')
                ids.add(c['id'])
            for file in ('README.md','references/advanced.md','assets/evidence-contract.md'):
                if not (d/file).is_file(): raise ValueError(f'missing {file}')
        except (OSError,ValueError,TypeError,AttributeError,yaml.YAMLError) as e: errors.append(f'{d.name}: {e}')
    if not dirs: errors.append('empty catalog')
    return errors
if __name__=='__main__':
    errors=validate(ROOT); print('\n'.join(errors) if errors else 'Skill metadata, links and evaluation fixtures validated'); sys.exit(bool(errors))
