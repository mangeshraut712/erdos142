"""Make the private supplementary volumes and ordered parent input lists."""
import re, json, hashlib, os
from pathlib import Path

os.umask(0o077)
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
parts={
 'base':'extension scaled localization rigidity countermodels indistinguishable cut_equivalence adaptive_cuts',
 'pressure':'sparse_pressure sharp_pressure greedy_entropy greedy_global fractional_entropy critical_limit soft_greedy',
 'profile':'power_budget flat_budget profile_sharpen profile_obstruction profile_lift profile_general',
 'scaling':'interval_boxes circle_chain interval_scale polynomial_chain large_k_degree large_k_containers large_k_pressure',
 'intervals':'interval_defects interval_compression interval_growth three_errors two_errors strict_seven strict_endpoint near_union thin_sums',
 'contact':'critical_lift critical_cover contact_defects angular_defects binary_contact small_angle',
 'spectra':'step_sharpness tag_increment intercept_entropy variance_growth conditional_entropy dependent_growth tilted_entropy difference_obstruction spectrum_energy spectral_bridge',
 'moments':'dual_powers',
 'shift':'arithmetic_gap shift_gap kernel_transfer',
 'geometry':'paraboloid_spread paraboloid_profile finite_pl spread_gap horizontal_gap local_transport local_spread fiber_spread fiber_profile conditional_profile frozen_profile rankin_grid rankin_profile rankin_induced chart_induced',
}
volumes={
 'counts':('Short independent samples and linear scores', 'Volume I',
 r'''This volume combines the finite local tests, the fixed-size entropy comparison and their consequences for possible counting formulas. It includes the parent comparisons used in the argument. The unweighted lower profile is a sufficient hypothesis. The arithmetic examples with a gap have no demonstrated proximity to the actual extremal size on their ambient intervals.''',
 'SPARSE_COUNTING EXCEPTIONAL_DROPS base pressure MATCHING_COUNT ENTROPY_SCALES QUADRATIC_TEST UNWEIGHTED_PROFILE SAMPLE_OPTIMIZER profile scaling'),
 'intervals':('Interval growth, defects and the linear profile', 'Volume II',
 r'''We give comparisons for interval maxima, consequences of density drops and tests for the proposed lower profile. In particular the final sections relate ordered defects to nearly maximizing interval scores. The preliminary comparisons involving the original first crossing use the fixed-size count theorem of Volume I. None of the tests establishes or refutes the full-sequence profile.''',
 'extension intervals contact'),
 'dispersion':('Dispersion and arithmetic obstructions', 'Volume III',
 r'''This volume includes the parent results on repeated sums and the input on torus geometry used in the constructions. The entropy and spectral estimates impose conditions on nearly extremal sets. The induced obstructions show limitations of several weaker tests and do not establish a counterexample at the extremal scale.''',
 'SPARSE_COUNTING POWER_FLATTENING MIXING_POWERS SPARSE_MIXING AFFINE_CUTS spectra PAIRED_SPECTRUM moments shift TORUS_OBSTRUCTION geometry')
}
refs={
 'small':r'Private working paper, \emph{Estimating progression-free maxima from counts of small sets}, 13 December 2026.',
 'KP':r'M.~Kwan and H.~T.~Pham, \emph{Nonlinear lower-tail large deviations at criticality}, arXiv:2610.10233v2.',
 'weightedpaths':r'Private working paper on weighted paths, Section E.',
 'asym':r'B.~Green, \emph{The asymmetric Balog--Szemer\'edi--Gowers theorem}, lecture notes.',
}

def get(f):
    return Path(f+'.tex').read_text()

def digest(f):
    return hashlib.sha256(get(f).encode()).hexdigest()

def texinputs(fs):
    return ''.join(r'\input{'+f+'}\n' for f in fs)

def cited(t):
    return set(re.findall(r'\\cite(?:\[[^]]*\])?\{([^{}]+)\}',t))

def inline_refs(t):
    return set(re.findall(r'\\(?:eq)?ref\{([^{}]+)\}',t))

def labels(t):
    return re.findall(r'\\label\{([^{}]+)\}',t)

def expand(line):
    return [f for key in line.split() for f in (
           parts[key].split() if key in parts else
           ([key] if key.islower() else ['../../'+key]))]

def write_stable(file,text):
    path=Path(file)
    if not path.exists() or path.read_text()!=text:path.write_text(text)

def check_order(fs):
    assert len(fs)==len(set(fs))
    D={}
    for f in fs:
        for key in labels(get(f)):
            assert key not in D,(key,D[key],f)
            D[key]=f
    for f in fs: assert inline_refs(get(f))<=D.keys(),(f,inline_refs(get(f))-D.keys())
    return D

def build():
    fs=[f for line in parts.values() for f in line.split()]
    assert len(fs)==len(set(fs))
    expected={f for f in re.findall(r'\\input\{([^}]+)\}',get('sparse-proof-test')) if not f.startswith('../')}
    assert set(fs)==expected, (set(fs)-expected,expected-set(fs))
    for name,line in parts.items():
        write_stable('parent_'+name+'.tex',texinputs(['audit/sparse/'+f for f in line.split()]))
    manifest={'bundles':{name:line.split() for name,line in parts.items()},'volumes':{}}
    for name,(title,author,desc,line) in volumes.items():
        files=expand(line)
        D=check_order(files)
        text='\n'.join(get(f) for f in files)
        cites=cited(text)
        assert cites<=refs.keys(),(name,cites-refs.keys())
        bib=''
        if cites:
            bib='\\begin{thebibliography}{9}\n\\raggedright\n'
            bib+=''.join(r'\bibitem{'+k+'} '+refs[k]+'\n' for k in sorted(cites))
            bib+='\\end{thebibliography}\n'
        stem='sparse_'+name
        write_stable(stem+'_list.tex',texinputs(files))
        main=r'\input{sparse_preamble}'+'\n'+r'\begin{document}'+'\n'
        main+=r'\sparseintro{'+title+'}{'+author+'}{'+desc+'}\n'
        main+=texinputs([stem+'_list'])+bib+'\\end{document}\n'
        write_stable(stem+'.tex',main)
        manifest['volumes'][name]=[dict(file=f+'.tex',sha256=digest(f),
          explicit_inputs=sorted({D[k] for k in inline_refs(get(f))}-{f})) for f in files]
        print(name,len(files),'inputs,',len(D),'distinct labels')
    integrated=expand('SPARSE_COUNTING EXCEPTIONAL_DROPS base pressure MATCHING_COUNT ENTROPY_SCALES QUADRATIC_TEST UNWEIGHTED_PROFILE SAMPLE_OPTIMIZER profile scaling POWER_FLATTENING MIXING_POWERS SPARSE_MIXING AFFINE_CUTS spectra PAIRED_SPECTRUM moments shift TORUS_OBSTRUCTION geometry intervals contact')
    D=check_order(integrated)
    for extra in ['../../LOWER_BOUND_RESEARCH','../../CRITICAL_SCORE','../../SCALE_CONTACT','../../COLUMN_THRESHOLD','../../HIGH_K_COEFFICIENTS']:
        assert not (set(labels(get(extra)))&set(D)),(extra,set(labels(get(extra)))&set(D))
    print('all',len(fs),'private fragments,',len(integrated),'parent and private inputs,',len(D),'distinct labels')
    manifest['integration_order']=[f+'.tex' for f in integrated]
    write_stable('sparse_manifest.json',json.dumps(manifest,indent=2)+'\n')

if __name__=='__main__': build()
