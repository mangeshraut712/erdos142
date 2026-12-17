# Private formalization checkpoint

The end-to-end theorem is open. No external publication or communication.

* The exact signed geometric envelope, including all 49 plane mirror checks, is scorable in Lean. See Concrete.lean. Its interior is measurable by construction. This envelope uses explicit path and support conditions. There is no claim of set equality with the manuscript.
* The volume bound on that interior has checked proofs for 11 through 41 using the high box. See Base.lean. This does not supply the recurrent volume inequalities.
* Sections.lean checks the two real section formulas. Ordinary.lean checks the ordinary scalar quadrature. SignedCells.lean checks the two moment arrays and the signed scalar contributions from the candidate rows. Continuum.lean checks the cell interpolation implication and arithmetic error allowances.
* The computational checks have distinct roles from the mass proof. The sum in SignedCells uses 663671, 119848 and 16795 as literals. Their justifications as geometric integral bounds remain separate. The sharp X and Z updates use fixed auxiliary step data. Their full row computation is in progress. Regenerate and compile with runrows.py after building the dependencies.
