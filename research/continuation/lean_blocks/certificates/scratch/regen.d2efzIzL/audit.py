"""Check this private directory and its saved transcripts. Only Lean checks proofs."""
import hashlib,re
from pathlib import Path
if not __debug__:raise RuntimeError("Run without optimization")
def check():
    groups=[f'Group{i:03d}' for i in range(28,400,12)]
    numeric=['Fast','Residues','Sums','CoeffData']+groups
    proof=Path('proofs').read_text().split()
    files={p.stem for p in Path('.').glob('*.lean')}
    assert set(numeric+proof)==files
    assert len(set(numeric+proof))==len(numeric+proof)
    known=set()
    src={}
    reports=0
    for m in numeric+proof:
        s=Path(m+'.lean').read_text()
        src[m]=s
        for dep in re.findall(r'^import ([\w.]+)',s,re.M):
            if dep.startswith('Mathlib.'):continue
            if dep in files:assert dep in known,(m,dep)
            else:assert any((Path(d)/(dep+'.lean')).is_file() for d in ('..','../nested')),(m,dep)
        assert not re.search(r'\b(sorry|sorryAx|admit|unsafe|axiom|native_decide|ofReduceBool|ofReduceNat|extern|implemented_by|run_tac|run_elab)\b',s),m
        known.add(m)
        assert Path(m+'.olean').is_file(),m
        if m in groups:
            d=hashlib.sha256(b''.join(src[k].encode() for k in ['Fast','Residues','Sums',m])).hexdigest()
            assert Path('logs/'+m+'.ok').read_text()==d
            log=Path('logs/'+m+'.txt').read_text()
            a=int(m[5:])
            assert re.findall(r'^theorem b(\d+) :',s,re.M)==[str(i) for i in range(a,a+12)]
            assert s.count('decide +kernel')==12
        else:
            log=Path('logs/'+('data' if m in ['Fast','Residues','Sums'] else m)).read_text()
        assert 'checking '+m+'\n' in log and not re.search(r'sorryAx|failed|error:|warning:|timeout',log,re.I),m
        axioms=re.findall(r"'Signed\.\w+\.(\w+)' depends on axioms: \[(.*?)\]",log)
        none=re.findall(r"'Signed\.\w+\.(\w+)' does not depend on any axioms",log)
        assert set(none+[n for n,g in axioms])==set(re.findall(r'^#print axioms (\w+)',s,re.M)),m
        for n,g in axioms:assert set(g.split(', '))<={'propext','Quot.sound','Classical.choice'},(n,g)
        reports+=len(none)+len(axioms)
    for category,mods in [('Numeric',numeric),('Proof',proof)]:
        lines=Path('logs/replay'+category).read_text().splitlines()
        if category=='Proof':
            for t in ('Affine','Low','Z','Gate','Bonus'):
                f=Path('logs/replay'+t)
                if f.exists():lines.extend(f.read_text().splitlines())
        assert sorted(lines)==sorted('replaying '+n for n in mods),(category,lines[-2:])
    assert 'theorem tableLower : Step.TableLower :=' in src['TableProof']
    assert '(q : LowComparison)' in src['Induction'] and '(step : TerminalStep)' in src['Induction']
    assert 'All 886 direct entries matched. Sum 497981927' in Path('logs/direct').read_text()
    assert 'theorem signedPaid' in src['SignedMesh'] and 'theorem removeSigned' in src['SignedMesh']
    assert "(p : RegularEstimate) (step : TerminalStep)" in Path("logs/SignedMesh").read_text()
    assert "4215/16 425/4 5915/16" in Path("logs/positive").read_text()
    assert 'theorem lowComparison : LowComparison :=' in src['LowComplete']
    assert 'theorem regularEstimate : RegularEstimate :=' in src['LowComplete']
    assert 'Signed.Flow.lowComparison : LowComparison' in Path('logs/LowComplete').read_text()
    assert 'rateFromTerminal (step : TerminalStep) (m : ℕ)' in Path('logs/LowComplete').read_text()
    assert 'theorem zLowPropagation' in src['ZPhysical'] and 'theorem zInitial' in src['ZPhysical']
    assert 'theorem upperLowPaid' in src['GateFubini'] and 'theorem gateTotal' in src['GateFubini']
    assert 'theorem signedArea' in src['SignedTop'] and 'theorem bonusTotal' in src['BonusFubini']
    assert 'theorem upperWithCosts' in src['BonusFubini']
    print(len(known),'modules,',reports,'axiom lists and complete replay coverage checked.')
    print('TableLower and LowComparison have no hypotheses. The all-moduli implication still takes TerminalStep.')
if __name__=='__main__':check()
