from pathlib import Path
names = Path("modules").read_text().split()
if len(set(names)) != len(names) or sorted(names) != sorted(p.stem for p in Path(".").glob("*.lean")):
    raise ValueError("source list mismatch")
objects={p.stem for p in Path(".").glob("*.olean")}
if objects.difference(names):
    raise ValueError(f"stale objects in import root {objects.difference(names)}")
for name in names:
    for parent in ("..", "../..", "../../..", "../../../nested"):
        for suffix in (".lean", ".olean"):
            candidate = Path(parent,name+suffix)
            if candidate.exists():
                raise ValueError(f"module collision with {candidate}")
print("Distinct module names across all project search roots")
