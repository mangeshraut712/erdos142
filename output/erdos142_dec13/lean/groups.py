"""Group unmodified Lean source bodies to amortize Mathlib import overhead.

Run from the pinned external build directory after the two-module Basic build.
No proof script is edited. Import headers change and sibling declarations may
be visible. Final conclusions must still pass Lean's kernel and axiom audit.
"""
import argparse
import re
import os
import time
import subprocess
from pathlib import Path
from hashlib import sha256
import json
import replay

def header_body(s):
    body=re.sub(r'\A(?:import [^\n]+\n)+\s*', '',s)
    assert body.startswith('namespace OAI\n') and body.rstrip().endswith('end OAI')
    assert not re.search('^import ',body,re.M)
    return body

def make(src, graph, paths, out, limit, stops, isolates):
    # Preserve the declarations used by the separate translation.
    basic=replay.BASE+'Results.Basic'
    used={basic,replay.BASE+'Model'}
    order=[]
    def descend(k):
        if k in used:
            return
        used.add(k)
        for dep in graph[k]:
            descend(dep)
        order.append(k)
    descend(replay.DEFAULT_ROOT)
    assert len(used)==4136
    isolated=set()
    def take(k):
        assert k not in (basic, replay.BASE+'Model')
        if k in isolated:
            return
        isolated.add(k)
        for j in graph[k]:
            take(j)
    for k in isolates:
        take(k)
    # Place each reduced Mathlib import closure apart from any full import.
    if isolated:
        first=min(order.index(k) for k in isolated)
        order=order[:first]+[k for k in order[first:] if k in isolated]+[k for k in order[first:] if k not in isolated]
    def priorize(earlier, later):
        before=order.index(later)
        if order.index(earlier)<before:
            return
        closure=set()
        def visit(k):
            if k in closure:
                return
            closure.add(k)
            for j in graph[k]:
                visit(j)
        visit(earlier)
        assert later not in closure
        rest=order[before:]
        order[before:]=[k for k in rest if k in closure]+[k for k in rest if k not in closure]
    # This probability identity needs the original subtype instance.
    priorize(replay.BASE+'Probability.UniformSelectedCoefficientProductLaw',
             replay.BASE+'Geometry.SpatialPivotNormalization')
    # These sources open root Finset before importing the OAI.Finset
    # declarations of Probability.BSGDensity. Keep the original visibility
    # by building this separate dependency closure on its own.
    start=order.index(replay.BASE+'Estimates.CommonFreeSunflower')
    front=set(order[:start])
    wave=set()
    def next_finset(k):
        if k in front or k in wave or k in (basic,replay.BASE+'Model'):
            return
        wave.add(k)
        for dep in graph[k]:
            next_finset(dep)
    for k in order[start:]:
        if re.search(r'(?m)^open (?:.* )?Finset\b',(src/paths[k]).read_text()):
            next_finset(k)
    assert len(wave)==14
    branch=[k for k in order[start:] if k in wave]
    other=[k for k in order[start:] if k not in wave]
    order[start:]=branch+other
    stops.update((branch[0],other[0]))
    # Two separate branches independently prove a theorem of the same
    # name and type. Preserve both proofs in separate import branches.
    stops.update(replay.BASE+m for m in [
        'Estimates.AllocatedReferencePrescribeData',
        'Dynamics.NormalizedTupleLargerBudget',
        'Estimates.AllocatedOriginalPrescribedMesh',
        # finite_card_real_grid_box also occurs in NativeGridRightDictionary.
        'Sampling.BoundedKernelGridEnumerationBudget',
        'Dynamics.FinitePrimitiveCorrectionBudget',
        'Estimates.AllocatedNormalizedCoefficientBounds',
        'Probability.AllocatedMixedLiftNormalizedMass',
        'Estimates.AllocatedExternalCandidateTaggedPairFamily'])
    # Two independent proofs concerning residue box slices must stay
    # in independent dependency closures until both are built.
    priorize(replay.BASE+'Lattices.DenseResidueScalarScoreNet',
             replay.BASE+'Estimates.AllocatedExternalCandidateTaggedPairFamily')
    # FiniteDifferenceStability uses Δ_[1]^[n], where the token ]^
    # would be shadowed by an exterior-power notation in full Mathlib.
    # Restore its exact direct imports in place.
    diff=replay.BASE+'Estimates.FiniteDifferenceStability'
    assert not graph[diff]
    isolated.add(diff)
    chunks=[]
    acc=[]
    size=0
    seen=set()
    for mod in order:
        b=header_body((src/paths[mod]).read_text())
        private=set(re.findall(r'^private (?:noncomputable )?\w+ (\S+)',b,re.M))
        weight=len(b.encode())
        if acc and (size+weight>limit or (private & seen) or mod in stops or (mod in isolated)!=(acc[0][0] in isolated)):
            chunks.append(acc)
            acc=[]
            size=0
            seen=set()
        acc.append((mod,b))
        size+=weight
        seen.update(private)
    if acc:
        chunks.append(acc)
    belongs={k:'OAI.Combinatorics.Progressions.Results.Basic' for k in (basic,replay.BASE+'Model')}
    out.mkdir(parents=True,exist_ok=True)
    plans=[]
    for ix,chunk in enumerate(chunks):
        ident='Chapter'+format(ix,'04')
        chunkset={k for k,b in chunk}
        parents={belongs[dep] for k,b in chunk for dep in graph[k] if dep not in chunkset}
        includes=set()
        if chunk[0][0] in isolated:
            for name in chunkset:
                includes.update(re.findall(r'^import (Mathlib\S*)', (src/paths[name]).read_text(), re.M))
        else:
            parents.add(basic)
        text=''.join('import '+k+'\n' for k in sorted(parents | includes))
        spans={}
        line=text.count('\n')
        for k,b in chunk:
            belongs[k]=ident
            text+='\n-- '+k+'\n'
            line+=2
            # A sibling in a grouped dependency declares OAI.Set. The
            # original module opens the root Set namespace. Supply the
            # original unqualified name through a local wrapper, without
            # changing its source text or proof.
            scope=k==replay.BASE+'Estimates.MixedCoveredRowReindex'
            # Other affected sibling closures also use mem_univ and
            # related names from Set. Scope the intended open per file.
            extra=ix>=67 and re.search(r'(?m)^open (?:.* )?Set\b',b)
            polynomial=ix>=105 and re.search(r'(?m)^open (?:.* )?MvPolynomial\b',b)
            if k==replay.BASE+'Lattices.FixedAffineResidueDescent':
                # Opening the root for the entire file would also
                # expose monomial in a later VectorPolynomial section.
                # Add the root open only in its own top-level section.
                assert polynomial and b.count('\nopen MvPolynomial\n')==1
                b=b.replace('\nopen MvPolynomial\n',
                            '\nopen MvPolynomial\nopen _root_.MvPolynomial -- scoped import repair\n')
                polynomial=False
            if polynomial:
                text+='section\nopen _root_.MvPolynomial\n'
                line+=2
            if scope or extra:
                text+=('section\nopen _root_.Set (univ)\n' if scope
                       else 'section\nopen _root_.Set\n')
                line+=2
            spans[k]=[line+1,line+b.count('\n')+int(not b.endswith('\n'))]
            text+=b+'\n'
            line+=b.count('\n')+1
            if scope or extra:
                text+='end\n'
                line+=1
            if polynomial:
                text+='end\n'
                line+=1
        p=out/(ident+'.lean')
        if not p.exists() or p.read_text()!=text:
            p.write_text(text)
        digest=sha256(text.encode()).hexdigest()
        plans.append({'id':ident,'prerequisites':sorted(parents),'lines':spans,'hash':digest})
    (out/'plan.json').write_text(json.dumps(plans,indent=1))
    print('planned',len(plans),'chapters',len(order),'additional modules',flush=True)
    return plans

def main(a):
    assert __debug__
    lib=Path('public-oai/lean').resolve()
    assert replay.git(lib,'rev-parse','HEAD')==replay.REV
    assert not replay.git(lib,'status','--porcelain','--','OAI/Combinatorics/Progressions')
    version=subprocess.check_output(['lean','--version'],text=True).strip()
    assert '4.34.1' in version
    out=a.dir.resolve()
    graph,paths=replay.collect(lib)
    plans=make(lib,graph,paths,out,a.limit,set(a.stop_before),set(a.isolate))
    if a.plan:
        return
    env=os.environ.copy()
    env['LEAN_PATH']=str(out)+os.pathsep+Path('proof-build/leanpath.txt').read_text().strip()
    env['LEAN_NUM_THREADS']=str(a.j)
    initial=time.monotonic()
    checked={replay.BASE+'Results.Basic':sha256(
        Path('proof-build/lib/OAI/Combinatorics/Progressions/Results/Basic.olean').read_bytes()).hexdigest()}
    for ix,plan in enumerate(plans):
        if ix>=a.end:
            break
        k=plan['id']
        key=sha256((version+replay.REV+plan['hash']+''.join(checked[j] for j in plan['prerequisites'])).encode()).hexdigest()
        stamp=out/(k+'.ok')
        obj=out/(k+'.olean')
        if obj.is_file() and stamp.is_file():
            digest=sha256(obj.read_bytes()).hexdigest()
            if stamp.read_text()==key+' '+digest:
                checked[k]=digest
                continue
        stamp.unlink(missing_ok=True)
        log=out/(k+'.txt')
        print('start',k,len(plan['lines']),'modules',time.ctime(),flush=True)
        start=time.monotonic()
        with log.open('w') as f:
            rc=subprocess.run(['nice','-n','5','lean','-j'+str(a.j),
               '-DautoImplicit=false','-DElab.async=false','-DmaxHeartbeats=5000000','-o',obj.name,k+'.lean'],
               cwd=out,stdout=f,stderr=subprocess.STDOUT,env=env).returncode
        if rc or not obj.is_file():
            raise RuntimeError(k+' return '+str(rc)+'\n'+log.read_text()[:1200])
        messages=log.read_text()
        assert not re.search(r'uses .sorry.|failed to synthesize|: error',messages)
        digest=sha256(obj.read_bytes()).hexdigest()
        stamp.write_text(key+' '+digest)
        checked[k]=digest
        sec=round(time.monotonic()-start,1)
        print('checked',k,'in',sec,'seconds, run',round(time.monotonic()-initial,1),flush=True)
    if len(checked)==len(plans)+1:
        print('All groups passed.',plans[-1]['id'])
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--dir',type=Path,default=Path('groups'))
    parser.add_argument('--plan',action='store_true')
    parser.add_argument('--limit',type=int,default=380000)
    parser.add_argument('--stop-before',action='append',default=[])
    parser.add_argument('--isolate',action='append',default=[replay.BASE+'Estimates.TruncatedSeriesFiltration'])
    parser.add_argument('--end',type=int,default=9999)
    parser.add_argument('-j',type=int,default=1)
    main(parser.parse_args())
