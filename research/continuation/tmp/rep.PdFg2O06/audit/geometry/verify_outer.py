"""Recheck CE implication tests for the new low boundary and exact deletion."""
from outer_cert import KNOTS, E, geometry_tests, old
from pathlib import Path
import json
assert __debug__
old.NODES=KNOTS
n=geometry_tests()
source=(E/'geometry.py').read_text()
i=source.index('def extra(r,t,s):')
j=source.index('def inner(t,s):',i)
part='''def extra(r,t,s):
    g=RealVal(0)
    for (a,b),(c,d) in reversed(list(zip(NEW_NODES,NEW_NODES[1:]))):
        g=If(r<q(c),q(b)+(r-q(a))*(d-b)/(c-a),g)
    return Or(r<q(500),And(t>=U(r)-1+g,Not(active(r,t,s))))
'''
source=source[:i]+part+source[j:]
exec(compile(source,str(E/'geometry.py'),'exec'),{'__file__':str(E/'geometry.py'),'NEW_NODES':KNOTS})
