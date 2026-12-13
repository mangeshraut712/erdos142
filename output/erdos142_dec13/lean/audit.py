"""Read-only source and build audit, independent of the grouping implementation.

Run in the prepared external directory using Python 3.11+ and Lean 4.34.1.
The optional artifact digest checks apply to one run on one platform.
"""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    sys.exit("Keep assertions enabled.")
os.environ['GIT_NO_LAZY_FETCH']='1'
os.environ['GIT_TERMINAL_PROMPT']='0'
ROOT=Path(__file__).resolve().parent
PUB=Path("public-oai")
ML=Path("mathlib")
SRC=PUB/"lean"
OUT=Path("groups")
LIB=Path("proof-build/lib")
REV="adc7f1241b42e322a6451854ab7e4b4c146bf78a"
MATH="d13f23b723b8a846827a245b89c10fc7d3f11612"
PRE="OAI.Combinatorics.Progressions."
MAIN=PRE+"Results.Conclusions"
BASIC=PRE+"Results.Basic"
MODEL=PRE+"Model"
AP="FormalConjecturesForMathlib/Combinatorics/AP/Basic"
REPAIR="open _root_.MvPolynomial -- scoped import repair"
TOPS=["OAI.Erdos3.manuscriptReciprocalProgressionTheorem",
      "OAI.Erdos3.manuscriptQuantitativeDensityTheorem",
      "PrivateAudit.erdos_3", "PrivateAudit.erdos_142_logarithmic",
      "PrivateAudit.erdos_142_from_qualitative", "PrivateAudit.ternary_series",
      "PrivateAudit.any_log_power"]
def sha(b):
    return hashlib.sha256(b).hexdigest()
def filehash(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def git(path,*args):
    return subprocess.check_output(["git","-C",str(path),*args],text=True).strip()
def pins():
    assert git(PUB,"rev-parse","HEAD")==REV
    assert git(ML,"rev-parse","HEAD")==MATH
    manifest=json.loads((SRC/"lake-manifest.json").read_text())
    allpkgs={d["name"]:d["rev"] for d in manifest["packages"]}
    assert allpkgs["mathlib"]==MATH
    pkgs=json.loads((ML/"lake-manifest.json").read_text())["packages"]
    assert len(pkgs)==8
    for d in pkgs:
        pkg=d["name"]
        assert re.fullmatch("[A-Za-z0-9-]+",pkg)
        assert git(ML/".lake/packages"/pkg,"rev-parse","HEAD")==allpkgs[pkg]==d["rev"]
    assert (SRC/"lean-toolchain").read_text().strip()=="leanprover/lean4:v4.34.1"
    ap=Path("standin")/(AP+".lean")
    assert blob(ap.read_bytes())=="c081b077c0faaaa69dd9d4d8e993766bb0254d0c"
    print("OpenAI",REV)
    print("Mathlib",MATH,"and 8 dependency pins")
    print("AP definitions SHA-256",filehash(ap))
def sources():
    rows=git(PUB,"ls-tree","-r",REV,"--","lean/OAI/Combinatorics/Progressions").splitlines()
    contents={}
    deps={}
    summary=hashlib.sha256()
    for row in rows:
        meta,loc=row.split("\t")
        if not loc.endswith(".lean"):
            continue
        mode,typ,digest=meta.split()
        assert typ=="blob" and mode=="100644"
        b=(PUB/loc).read_bytes()
        assert blob(b)==digest,loc
        summary.update((loc+"\t"+sha(b)+"\n").encode())
        mod=loc[5:-5].replace("/",".")
        ls=b.decode().splitlines()
        assert mod not in contents
        contents[mod]=ls
        deps[mod]=[]
        for ln in ls:
            if ln.startswith("import "):
                name=ln.split()[1]
                if name.startswith(PRE):
                    deps[mod].append(name)
                else:
                    assert name.startswith("Mathlib")
    assert len(contents)==4774
    closure={MAIN}
    queue=[MAIN]
    while queue:
        for step in deps[queue.pop()]:
            if step not in closure:
                closure.add(step)
                queue.append(step)
    assert len(closure)==4136 and {BASIC,MODEL}<=closure
    print("Public blobs",len(contents),"digest of ordered path and SHA-256 records",summary.hexdigest())
    print("Conclusion closure",len(closure),"including two separate modules")
    return contents,deps,closure
def check(args):
    pins()
    contents,deps,closure=sources()
    version=subprocess.check_output(["lean","--version"],text=True).strip()
    assert "4.34.1" in version
    print(version)
    plan=json.loads((OUT/"plan.json").read_text())
    assert len(plan)==154
    stamps={}
    abi=sha((version+REV+MATH+"autoImplicit=false").encode())
    mods={MODEL:BASIC,BASIC:BASIC}
    objrecords={}
    for name in [MODEL,BASIC]:
        o=LIB/(name.replace(".","/")+".olean")
        dg=filehash(o)
        assert Path("proof-build/logs",name+".pass").read_text()==abi+" "+dg
        objrecords[name]=dg
        if name==BASIC:
            stamps[name]=dg
    opens=collections.Counter()
    repair_count=0
    nchars=0
    for ix,g in enumerate(plan):
        part="Chapter%04d"%ix
        assert g["id"]==part
        data=(OUT/(part+".lean")).read_bytes()
        assert sha(data)==g["hash"]
        lines=data.decode().splitlines()
        headers=set()
        start=0
        while lines[start].startswith("import "):
            assert re.fullmatch(r"import [a-zA-Z0-9_.]+",lines[start])
            headers.add(lines[start][7:])
            start+=1
        assert sorted(h for h in headers if not h.startswith("Mathlib"))==g["prerequisites"]
        assert all(p in stamps for p in g["prerequisites"])
        prior=0
        for mod,(first,last) in g["lines"].items():
            assert mod not in mods and 1<=first<=last<=len(lines)
            for dep in deps[mod]:
                assert dep in mods and (mods[dep]==part or mods[dep] in headers),(mod,dep)
            outside=[ln for ln in lines[start:first-1] if ln]
            assert outside[:prior]==["end"]*prior
            assert outside[prior]=="-- "+mod
            wrappers=outside[prior+1:]
            assert len(wrappers)%2==0
            prior=len(wrappers)//2
            for i in range(prior):
                assert wrappers[2*i]=="section"
                op=wrappers[2*i+1]
                assert op in ["open _root_.Set","open _root_.Set (univ)","open _root_.MvPolynomial"]
                opens[op]+=1
            in_src=contents[mod]
            # Locate the start by syntax, independently of the bundler's pattern.
            j=in_src.index("namespace OAI")
            assert all(not ln.strip() or ln.startswith("import ") for ln in in_src[:j]),mod
            out_src=lines[first-1:last]
            if REPAIR in out_src:
                assert mod==PRE+"Lattices.FixedAffineResidueDescent" and ix==117
                k=out_src.index(REPAIR)
                assert k>=1 and out_src[k-1]=="open MvPolynomial"
                del out_src[k]
                repair_count+=1
            assert out_src==in_src[j:], (mod,len(out_src),len(in_src[j:]))
            nchars+=len(out_src)
            start=last
            mods[mod]=part
        assert [ln for ln in lines[start:] if ln]==["end"]*prior
        key=sha((version+REV+g["hash"]+"".join(stamps[dep] for dep in g["prerequisites"])).encode())
        dg=filehash(OUT/(part+".olean"))
        assert (OUT/(part+".ok")).read_text()==key+" "+dg
        assert not re.search(r"uses .sorry.|: error|failed to synthesize",(OUT/(part+".txt")).read_text())
        stamps[part]=dg
        objrecords[part]=dg
    assert repair_count==1 and set(mods)==closure and mods[MAIN]=="Chapter0153"
    print("All 154 chapters passed provenance and artifact stamp checks")
    print("Original body lines",nchars,"scope insertion count",repair_count)
    print("Outer namespace openings",sorted(opens.items()))
    print("Plan SHA-256",filehash(OUT/"plan.json"))
    main=(ROOT/"ApplyResults.lean").read_text()
    assert main.replace("import "+MAIN+"\n","import Chapter0153\n")== (OUT/"ApplyResults.lean").read_text()
    for name in [AP,"Bridge","FromReciprocal"]:
        objrecords[name]=filehash(LIB/(name+".olean"))
    objrecords["ApplyResults"]=filehash(OUT/"ApplyResults.olean")
    for n in ["ApplyResults","FromReciprocal","Bridge","CheckBridge","ReplayClosure"]:
        objrecords[n+".lean"]=filehash(ROOT/(n+".lean"))
    if args.verify:
        assert objrecords==json.loads((ROOT/"checked_objects.json").read_text())
        print("All recorded object and local source hashes agree")
    if args.record:
        assert not args.verify
        with (ROOT/"checked_objects.json").open("x") as f:
            json.dump(objrecords,f,sort_keys=True,indent=1)
            f.write("\n")
    expected=["'"+n+"' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in TOPS]
    assert Path("apply.log").read_text().splitlines()==expected
    print("Axiom reports checked for",len(TOPS),"roots")
    if args.fresh:
        fresh=Path("fresh.log").read_text().splitlines()
        assert sorted(x for x in fresh if x.startswith("axiom "))==[
            "axiom Classical.choice","axiom Quot.sound","axiom propext"]
        assert "replaying 135057 declarations" in fresh and "Finished fresh replay." in fresh
        assert [x for x in fresh if x.startswith("kernel checked ")]==["kernel checked "+n for n in TOPS]
        print("Fresh replay records checked for 135057 dependencies and seven root type comparisons")
    if args.extended:
        extra = ["PrivateAudit.Witness.finite_universal","PrivateAudit.weighted_criterion","PrivateAudit.qualitative_uniform_iff","PrivateAudit.extrema_equal","PrivateAudit.qualitative_iff_subtype","PrivateAudit.uniform_reciprocal"]
        observed=Path("Universal.log").read_text().splitlines()+Path("Correspondence.log").read_text().splitlines()
        assert observed==["'"+n+"' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in extra]
        assert not args.verify or args.fresh
        supp={}
        for n in ["Universal","Correspondence","Quarter"]:
            supp[n+".lean"]=filehash(ROOT/(n+".lean"))
            supp[n]=filehash(LIB/(n+".olean"))
        if args.verify:
            assert supp==json.loads((ROOT/"added_objects.json").read_text())
        print("Extra axiom reports checked for",len(extra),"more roots")
        if args.fresh:
            ext=Path("fresh13.log").read_text().splitlines()
            assert sorted(x for x in ext if x.startswith("axiom "))==[
                "axiom Classical.choice","axiom Quot.sound","axiom propext"]
            assert "replaying 135121 declarations" in ext and "Finished fresh replay." in ext
            assert [x for x in ext if x.startswith("kernel checked ")]==["kernel checked "+n for n in TOPS+extra]
            print("Extended replay records checked for 135121 dependencies and 13 root type comparisons")
        qnames = ["PrivateAudit.Quarter.four_prefix","PrivateAudit.Quarter.four_weighted"]
        observed_q=Path("Quarter.log").read_text().splitlines()
        assert observed_q==["'"+n+"' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in qnames]
        if args.fresh:
            ext=Path("freshQuarter.log").read_text().splitlines()
            assert sorted(x for x in ext if x.startswith("axiom "))==[
                "axiom Classical.choice","axiom Quot.sound","axiom propext"]
            assert "replaying 10245 declarations" in ext and "Finished fresh replay." in ext
            assert [x for x in ext if x.startswith("kernel checked ")]==["kernel checked "+n for n in qnames]
            print("Factor four replay checked for 10245 dependencies and two separate root comparisons")
        if args.verify:
            for a,b in [("freshQuarter.log","kernelQuarter.txt"),("fresh.log","kernel.txt"),("fresh13.log","kernel13.txt"),
                        ("apply.log","axioms.txt"),("checkbridge.log","interface.txt")]:
                assert (ROOT/b).read_bytes()==Path(a).read_bytes(),b
            assert (ROOT/"extra_axioms.txt").read_text().splitlines()==observed+observed_q
            print("Recorded transcripts match the build directory")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--extended",action="store_true")
    p.add_argument("--fresh",action="store_true")
    p.add_argument("--verify",action="store_true",help="also compare with this machine's recorded hashes")
    p.add_argument("--record",action="store_true",help="write initial hashes in this script directory")
    check(p.parse_args())
