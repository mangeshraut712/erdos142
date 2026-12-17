import CellEvaluator
open Signed.Lower
def main : IO Unit := do
  let input ← IO.getStdin
  let mut rows := #[]
  for _ in [:51] do
    let line ← input.getLine
    let row := (line.trimAscii.toString.splitOn " ").filterMap String.toNat?
    if row.length != 565 then throw (IO.userError "bad input")
    rows := rows.push row.toArray
  let result := fast (fun j => rows[j]?.getD #[])
  IO.println s!"raw {result}"
  IO.println s!"credit {result*10^9/(4000*10^12*64*562123001)}"
  if result != 95504669097619953346909 then throw (IO.userError "disagreement")
#print axioms main
