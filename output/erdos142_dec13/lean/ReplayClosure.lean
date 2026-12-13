import Lean.CoreM
import Lean.Replay

/-! Kernel replay of the transitive declaration closure in an empty environment.
This uses the Lean 4.34.1 kernel. It is a second pass, with no new trust root. -/
open Lean

def wanted : Array Name := #[
   `OAI.Erdos3.manuscriptReciprocalProgressionTheorem,
   `OAI.Erdos3.manuscriptQuantitativeDensityTheorem,
   `PrivateAudit.erdos_3, `PrivateAudit.erdos_142_logarithmic,
   `PrivateAudit.erdos_142_from_qualitative,
   `PrivateAudit.ternary_series, `PrivateAudit.any_log_power]

def sweep (env : Environment) (seeds : Array Name) : IO (Std.HashMap Name ConstantInfo) := do
  let mut more := seeds
  let mut all : Std.HashMap Name ConstantInfo := {}
  let mut ax : NameSet := {}
  while !more.isEmpty do
    let n := more.back!
    more := more.pop
    if all.contains n then continue
    let some c := env.find? n | throw <| IO.userError s!"missing {n}"
    if c.isUnsafe || c.isPartial then
      throw <| IO.userError s!"partial or unsafe {n}"
    all := all.insert n c
    if all.size % 100000 == 0 then
      IO.println s!"collected {all.size}"
      (← IO.getStdout).flush
    match c with
    | .axiomInfo _ => ax := ax.insert n
    | .inductInfo info => more := more ++ info.all.toArray
    | .quotInfo _ => more := more.push `Eq
    | _ => pure ()
    for m in c.getUsedConstantsAsSet do
      if !all.contains m then more := more.push m
  for n in ax do
    IO.println s!"axiom {n}"
    unless n == `propext || n == `Classical.choice || n == `Quot.sound do
      throw <| IO.userError s!"unexpected axiom {n}"
  return all

unsafe def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  let mod := (args.headD "ApplyResults").toName
  let roots := if args.length ≤ 1 then wanted else (args.drop 1).toArray.map String.toName
  Lean.withImportModules #[{module := mod}] {} fun env => do
    let deps ← sweep env roots
    IO.println s!"replaying {deps.size} declarations"
    (← IO.getStdout).flush
    let fresh ← (← mkEmptyEnvironment).toKernelEnv.replay deps
    for n in roots do
      let some ci := fresh.find? n | throw <| IO.userError s!"root missing {n}"
      let .thmInfo _ := ci | throw <| IO.userError s!"not a theorem {n}"
      unless some ci.type == (env.find? n).map (·.type) do
        throw <| IO.userError s!"root type mismatch {n}"
      IO.println s!"kernel checked {n}"
    IO.println "Finished fresh replay."
