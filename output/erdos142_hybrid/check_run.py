"""Compare both independent runs, verify the spare margin and enclose the constants."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    sys.exit("Assertions must be enabled.")

def log_bounds(x, m=20):
    assert x > 1
    z = (x-1)/(x+1)
    partial = 2*sum((z**(2*j+1))/(2*j+1) for j in range(m))
    return partial, partial + 2*z**(2*m+1)/((2*m+1)*(1-z*z))

def verify(root):
    py = json.loads((root/"tower_checks.json").read_text())
    cpp = json.loads((root/"replay.json").read_text())
    assert py["status"] == cpp["status"] == "PASS"
    lam = Q(py["lambda_fraction"])
    assert lam == Q(cpp["lambda"]) == Q(112103, 200000)
    assert py["cells_per_unit"] == cpp["N"] == 400000
    assert py["seed"] == 10**10 and py["steps"] == cpp["step"] == 60
    assert py["cuts_per_thousand"] == [[495,1450],[550,1378],[676,1163]]
    assert py["nodes_per_thousand"] == [[500,150],[560,75],[640,0]]
    B, e, c = 2*10**10, Q(1,10**10), Q(1,10**12)
    for name in "XZ":
        row = cpp[name]
        assert [row[k] for k in ("min","max","sum")] == py[name+"_min_max_sum"]
        assert 0 < row["min"] <= row["max"] <= B
    assert py["R"] == cpp["R"]["value"] == 7998368718
    assert 0 < py["R"]/lam < B and c*B < Q(1,8)
    diffs = [cpp[k]["min_delta"] for k in "XZ"] + [cpp["R"]["delta"]]
    assert diffs == py["minimum_surpluses"] == [3006,3534,8359]
    assert lam*min(diffs) > 1000
    bump = Q(1,10**8)
    new = lam+bump
    assert new < 1
    assert py["R"]/lam - py["R"]/new <= B*bump/lam < 400
    assert B*bump == 200 and 10*e*B == 20
    assert 1000 - 400 - B*bump - 10*e*B == 380
    lo,hi = log_bounds(1/lam)
    bl,bh = log_bounds(Q(2))
    assert Q("2.15202095")**2 < 8*lo < 8*hi < Q("2.152021")**2
    assert Q("2.58484059")**2 < 8*lo/bh < 8*hi/bl < Q("2.584841")**2
    assert log_bounds(1/new)[1] < lo
    return {"status":"PASS","step":60,"minimum_surpluses":diffs,
            "rate":str(lam),"induction_rate":str(new),"reserved_margin":380,
            "natural_coefficient":["2.15202095","2.152021"],
            "base_two_coefficient":["2.58484059","2.584841"]}

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
    print(json.dumps(verify(root),indent=2,sort_keys=True))
