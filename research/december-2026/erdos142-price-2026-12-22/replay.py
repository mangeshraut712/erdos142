"""Omit only built-in Prim declarations from standalone text for antt-core."""
import re
import sys
from pathlib import Path
blocks=Path(sys.argv[1]).read_text().split('\n\n')
keep=[b for b in blocks if not re.match(r'^(?:[^"\n]* )?"Prim\.',b)]
assert len(keep)<len(blocks)
assert [b for b in blocks if 'erdos.' in b]==[b for b in keep if 'erdos.' in b]
Path(sys.argv[2]).write_text('\n\n'.join(keep))
