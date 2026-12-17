"""Produce private standalone and parent-relative lists of ordered TeX inputs."""
from pathlib import Path
import collections
import hashlib
import re
import json

groups=[
('public','The public result and its formal statement','PHASE1'),
('grid','Grid counts and translated progression tests',
 'SMOOTH_STEPS SMOOTH_RECURSION SIEVE_COUNTS MIXED_ANCHORS'),
('finite','Finite overlap tests and limitations',
 'GRAM PERSPECTIVE MIDPOINT MIXTURE BALANCED SPECTRAL UNIFORM LOCAL TRANSFER PRODUCTS '
 'PRODUCT_OBSTRUCTION PRODUCT_REFINEMENT BUFFER_OBSTRUCTION LOCAL_OBSTRUCTION '
 'CHEAP_OBSTRUCTION CHANNEL UNIVERSAL THRESHOLD'),
('gauss','Prediction and arithmetic scales',
 'predictive_1139 ODD PREDICTION_EXTENSION TWO_SHIFTS gaussian_1200 heat_1204 '
 'MATRIX_ENTROPY iteration_1230 PRICE shell_1235 SHARP_SCALE RANK_BARRIER '
 'LATENT_LABELS AFFINE_CENTERS THREE_FAMILIES'),
('shannon','Entropy of physical sums',
 'SHANNON MINORANT STEP_EXPANSION ROWS TREES BROAD MATRIX_COLUMNS ASYMMETRY'),
('fourier','Pairs of frequencies and additive energy',
 'FINITE_PAIRED HEREDITARY POSTERIOR_ENERGY SPLIT_POSTERIORS')]
borrowed=dict(predictive_1139='PREDICTIVE_LAWS',gaussian_1200='GAUSSIAN_TRANSFER',
              heat_1204='HEAT_TRANSFER',iteration_1230='GAUSSIAN_ITERATION',
              shell_1235='ARITHMETIC_SHELL')

base=Path(__file__).resolve().parent
assert base==Path.cwd()


def digest(name):
    return hashlib.sha256(Path(name).read_bytes()).hexdigest()


def inputs(names,mode):
    out=[]
    for tag in names:
        if tag in borrowed:
            if mode=='own':
                continue
            name=borrowed[tag] if mode=='parent' else tag
        elif mode in ('own','parent'):
            name='audit/phase1/'+tag
        else:
            name=tag
        if tag=='MATRIX_COLUMNS':
            out.append(r'\begingroup\let\mathsf\mathrm')
        out.append(r'\input{'+name+'}')
        if tag=='MATRIX_COLUMNS':
            out.append(r'\endgroup')
    return '\n'.join(out)+'\n'


for src,ref in borrowed.items():
    orig=Path('../../'+ref+'.tex')
    if orig.is_file():
        assert digest(src+'.tex')==digest(orig), (src,ref)
allfiles={p.stem for p in base.glob('[A-Z]*.tex')}
roots=[]
declarations=collections.Counter()
refs=set()
ordered=[]
for short,title,line in groups:
    names=line.split()
    if short=='gauss':
        roots.append(r'\addtocontents{toc}{\protect\clearpage}')
    roots+=[r'\clearpage',r'\part{'+title+'}',inputs(names,'local')]
    Path('parent_'+short+'.tex').write_text(inputs(names,'parent'))
    if short=='gauss':
        Path('parent_gauss_own.tex').write_text(inputs(names,'own'))
    for tag in names:
        p=Path(tag+'.tex')
        s=p.read_text()
        ordered.append(dict(bundle=short,source=p.name,sha256=digest(p),
                       from_parent=borrowed.get(tag)))
        declarations.update(re.findall(r'\\label\{([^}]+)\}',s))
        refs.update(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s))
assert allfiles=={Path(f['source']).stem for f in ordered if not f['from_parent']}
assert len(ordered)==len(allfiles)+len(borrowed)
assert not refs-set(declarations),refs-set(declarations)
assert len(declarations)==sum(declarations.values())
Path('section_manifest.json').write_text(json.dumps(ordered,indent=2)+'\n')
Path('phase1_list.tex').write_text('\n'.join(roots))
print('own sources',len(allfiles),'parent sources',len(borrowed),
      'labels',len(declarations),'resolved references',len(refs))

