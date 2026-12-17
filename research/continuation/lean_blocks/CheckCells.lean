import CellCheck
open Signed.OrdinaryCells
def main (args : List String) : IO Unit := do
  let n := ((args.head?.getD "5000").toNat?).getD 5000
  let input ← IO.getStdin
  let mut x := #[]
  for _ in [:51] do
    let s ← input.getLine
    let row := (s.trimAscii.toString.splitOn " ").filterMap String.toNat?
    if row.length != 565 then throw (IO.userError "bad input")
    x := x.push row.toArray
  let v := compute x n
  IO.println (repr v)
  IO.println s!"credit {awarded v}"
  if n == 5000 && !(v.rects == 22095093 && v.n1 == 39530464547 &&
      v.n2 == 1746591941 && v.slack == 35011 && v.highest < 5640 && awarded v == 663671) then
    throw (IO.userError "cell regression")
