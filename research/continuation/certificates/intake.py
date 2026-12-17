"""Check upstream file digests without writing to the working tree."""
import hashlib,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parents[1]
R=P.parents[1]
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
a=json.loads((R/'checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json').read_text())
d={n:('absent' if not (R/n).is_file() else 'changed') for n,h in a['file_sha256'].items() if not (R/n).is_file() or digest(R/n)!=h}
assert not d, d
v=R/'output/erdos142_continuation'
for line in (v/'SHA256SUMS').read_text().splitlines():
    h,name=line.split(maxsplit=1)
    assert digest(v/name)==h,name
print(json.dumps(dict(source="AUTONOMOUS_CHECKPOINT_20261213_release.json",n=len(a['file_sha256']),exceptions=d),indent=2))
