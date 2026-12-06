from pathlib import Path
import argparse, shutil, tempfile, os
ROOT=Path(__file__).resolve().parents[1]/'skills'
PROFILES={'codex':'.agents/skills','claude':'.claude/skills','generic':'skills'}
def install(dest,names,dry_run=False):
    sources={p.name:p for p in ROOT.iterdir() if p.is_dir() and (p/'SKILL.md').is_file()}
    names=list(dict.fromkeys(names))
    if not names or any(n not in sources for n in names): raise ValueError('Unknown or empty skill selection')
    dest=Path(dest).absolute()
    if any(p.is_symlink() for p in (dest,*dest.parents)): raise ValueError('Symlink destination')
    for n in names:
        if (dest/n).exists() or (dest/n).is_symlink(): raise FileExistsError(dest/n)
        if sources[n].is_symlink() or any(p.is_symlink() for p in sources[n].rglob('*')): raise ValueError('Symlink source')
    if not dry_run:
        dest.mkdir(parents=True,exist_ok=True)
        # Reserve each destination exclusively; never remove preexisting directories.
        created=[]
        try:
            for n in names:
                target=dest/n; target.mkdir();created.append(target)
                shutil.copytree(sources[n],target,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        except Exception:
            for target in reversed(created): shutil.rmtree(target)
            raise
    return [str(dest/n) for n in names]
if __name__=='__main__':
    p=argparse.ArgumentParser(); d=p.add_mutually_exclusive_group(required=True);d.add_argument('--dest');d.add_argument('--profile',choices=PROFILES);p.add_argument('--project',type=Path,default=Path.cwd());g=p.add_mutually_exclusive_group(required=True);g.add_argument('--all',action='store_true');g.add_argument('--skill',action='append');p.add_argument('--dry-run',action='store_true');a=p.parse_args()
    try: print('\n'.join(install(a.dest or a.project/PROFILES[a.profile],sorted(x.name for x in ROOT.iterdir() if x.is_dir()) if a.all else a.skill,a.dry_run)))
    except (ValueError,OSError) as e: p.exit(1,str(e)+'\n')
