import NestedCheck
open Signed.NestedCheck
def main : IO Unit := do
  let row := compute 886
  if valid row then
    IO.println s!"All {row.size} G entries match, sum {row.toList.sum}"
  else
    throw (IO.userError "nested check failed")
