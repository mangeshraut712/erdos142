"""Verify or extract a public notebook snapshot without running any research code."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
MANIFESTS = ROOT / "continuation/checkpoints"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("timestamp", nargs="?")
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    manifests = {p.stem: p for p in MANIFESTS.glob("*.json")}
    if args.verify:
        if args.timestamp or args.output:
            parser.error("Verification takes only the archive.")
    elif args.timestamp not in manifests or not args.output:
        parser.error("Select a checkpoint timestamp and a new output directory.")
    else:
        manifests = {args.timestamp: manifests[args.timestamp]}
    checksums = (ROOT / "ASSETS.sha256").read_text().splitlines()
    expected = next(s.split()[0] for s in checksums if s.endswith("  checkpoint-blobs.zip"))
    with args.archive.open("rb") as stream:
        if hashlib.sha256(stream.read()).hexdigest() != expected:
            raise SystemExit("Archive checksum mismatch")
        stream.seek(0)
        with ZipFile(stream) as archive:
            if args.output:
                args.output.mkdir(mode=0o700)
            verified = set()
            for path in manifests.values():
                for name, digest in json.loads(path.read_text())["files"].items():
                    if Path(name).is_absolute() or ".." in Path(name).parts:
                        raise SystemExit("Unsafe path")
                    if args.verify and digest in verified:
                        continue
                    data = archive.read("continuation/checkpoints/blobs/" + digest)
                    if hashlib.sha256(data).hexdigest() != digest:
                        raise SystemExit("Invalid blob for " + name)
                    verified.add(digest)
                    if args.output:
                        target = args.output / name
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with target.open("xb") as dest:
                            dest.write(data)
    print(len(manifests), "snapshots,", len(verified), "distinct files verified")


if __name__ == "__main__":
    main()
