"""Find the public argument's theorem labels in the original TeX, in document order."""
from pathlib import Path
import re, json
base = Path(__file__).resolve().parent / "public/build"
def source_order(name):
    for index,line in enumerate((base/(name+".tex")).read_text().splitlines(),1):
        match = re.fullmatch(r"\\input\{([^}]+)\}",line.strip())
        if match: yield from source_order(match[1])
        else: yield name,index,line
def index():
    env=r"theorem|lemma|proposition|corollary|claim|conjecture|definition|hypothesis|assumption|remark|example"
    seq=list(source_order("main")); rows=[]; labels=set()
    sec=0; num=0; appendix=False
    for i,(name,line,val) in enumerate(seq):
        if val.startswith(r"\appendix"):
            sec=0; appendix=True
        if val.startswith(r"\section{"): sec+=1; num=0
        m=re.match(r"^\\begin\{("+env+r")\}",val)
        if not m: continue
        num+=1
        # A label on the following line is common. Do not consume equation labels inside statements.
        x=" ".join(s for f,l,s in seq[i:i+5])
        mm=re.match(r"^\\begin\{\w+\}(?:\[.*?\])?\s*\\label\{([^}]+)\}",x)
        lab=mm.group(1) if mm else ""
        if lab:
            assert lab not in labels
            labels.add(lab)
        ref=str(sec) if not appendix else chr(64+sec)
        rows.append({"number":f"{ref}.{num}","kind":m.group(1),"label":lab,"path":name,"line":line})
    return rows
if __name__=="__main__":
    out=index()
    for r in out:
        print('{number:<5} {kind:<12} {label:<42} {path}:{line}'.format(**r))
