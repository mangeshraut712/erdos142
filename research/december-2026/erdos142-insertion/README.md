# BX verification

Run python3 check.py and compare with checks.log. Run python3 audit.py to check the notebook handoff, the three installed documents and tags. The installation script requires the saved BW inputs. The earlier [BW tests](../erdos142-routed/README.md) have their own saved outputs, now the inputs here.

For k equal to 3 and 4 the first pass enumerates all subsets for lengths k through 12 at z equal to 1/4, 1/3 and 2/5. It takes every maximizing set and every external singleton and pair. All 1,371 cases were infeasible for omissions. The program reduces each to one minimal obstruction and checks label incidences. A separate synthetic example checks the feasible price equality without claiming optimality.

The row pass uses z equal to 2/5, lengths k through 10, all price winners and all maximum even rows, skipping blocker lists longer than ten. It enumerates minimal infeasible families and computes both physical hitting numbers by exhaustive search, as well as testing the support count when applicable. Coordinates start at zero, with the larger parity class called even. This checks finite inequalities only.
