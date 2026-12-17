import Arrays
open Signed.Profiles
def main : IO Unit := do
  for a in [:51] do
    let row := (List.range 565).map fun i => toString (data (100+a) i)
    IO.println (String.intercalate " " row)
